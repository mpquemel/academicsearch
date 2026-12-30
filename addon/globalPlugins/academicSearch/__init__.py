# -*- coding: utf-8 -*-
# Academic Search Explorer Plugin para NVDA (API 2026+)

import os
import json
import threading
import urllib.parse
import webbrowser

import wx

import addonHandler
import globalPluginHandler
import scriptHandler
import ui
import gui
from logHandler import log

addonHandler.initTranslation()


# Rótulos traduzíveis das categorias (as chaves são os `id` do JSON; o JSON
# em si guarda nomes em pt_BR para uso como fallback).
CATEGORY_LABELS = {
	"ia_academic": _("Academic AI"),
	"bases_cientificas": _("Scientific bases and repositories"),
	"juridico": _("Law and legislation"),
	"estatisticas_saude": _("Statistics and health data"),
	"deep_web_busca": _("Advanced search and dorks"),
	"produtividade": _("Productivity tools"),
}


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	"""Plugin global para catalisar buscas acadêmicas estruturadas."""

	def __init__(self):
		super().__init__()
		self.db_path = os.path.join(os.path.dirname(__file__), "services_db.json")
		self.search_data = self.load_services_db()
		self._dialog = None

	def terminate(self):
		"""Limpa recursos ao descarregar o plugin."""
		self._dialog = None
		super().terminate()

	def load_services_db(self):
		"""Carrega o banco de dados JSON de categorias e rotas e valida o esquema."""
		if not os.path.exists(self.db_path):
			log.error("AcademicSearch: banco de dados ausente: %s", self.db_path)
			return {"categories": []}
		try:
			with open(self.db_path, "r", encoding="utf-8") as f:
				data = json.load(f)
		except json.JSONDecodeError:
			log.exception("AcademicSearch: JSON inválido: %s", self.db_path)
			return {"categories": []}
		except OSError:
			log.exception("AcademicSearch: erro ao ler %s", self.db_path)
			return {"categories": []}
		return self._validate_schema(data)

	@staticmethod
	def _validate_schema(data):
		if not isinstance(data, dict) or not isinstance(data.get("categories"), list):
			log.error("AcademicSearch: esquema inválido (categories ausente)")
			return {"categories": []}
		cats = []
		for cat in data["categories"]:
			if not isinstance(cat, dict):
				continue
			raw_services = cat.get("services")
			if not isinstance(raw_services, list):
				continue
			services = [
				s for s in raw_services
				if isinstance(s, dict) and isinstance(s.get("name"), str) and s.get("name")
				and str(s.get("url_template", "")).lower().startswith(("http://", "https://"))
			]
			if services:
				cats.append({"id": cat.get("id", ""), "name": cat.get("name", ""), "services": services})
		return {"categories": cats}

	@scriptHandler.script(
		description=_("Opens the Academic Search Explorer panel."),
		category=_("Academic Search"),
		gestures=["kb:nvda+shift+p"],
		speakOnDemand=True,
	)
	def script_open_academic_search(self, gesture):
		if not self.search_data or not self.search_data.get("categories"):
			ui.message(_("Error: academic services database unavailable."))
			return
		wx.CallAfter(self.show_search_dialog)

	def show_search_dialog(self):
		if self._dialog is not None:
			try:
				self._dialog.Raise()
			except Exception:
				pass
			return
		dialog = None
		try:
			gui.mainFrame.prePopup()
			try:
				dialog = AcademicSearchDialog(gui.mainFrame, self.search_data)
				self._dialog = dialog
				dialog.ShowModal()
			finally:
				self._dialog = None
				if dialog is not None:
					dialog.Destroy()
				gui.mainFrame.postPopup()
		except Exception:
			log.exception("AcademicSearch: erro ao exibir o diálogo")


class AcademicSearchDialog(wx.Dialog):
	"""Interface WxPython acessível para leitores de tela."""

	def __init__(self, parent, search_data):
		super().__init__(
			parent,
			title=_("Academic Search Explorer"),
			style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER,
		)
		self.search_data = search_data
		self.current_services = []
		self._submitted = False

		self.InitUI()
		self.SetSize((500, 450))
		self.SetMinSize((400, 300))
		self.Centre()

	def InitUI(self):
		main_sizer = wx.BoxSizer(wx.VERTICAL)
		categories = self.search_data.get("categories", [])

		lbl_query = wx.StaticText(self, label=_("Search &term:"))
		self.lbl_query = lbl_query
		self.txt_query = wx.TextCtrl(self, style=wx.TE_PROCESS_ENTER)

		lbl_cat = wx.StaticText(self, label=_("&Category:"))
		cat_choices = [self._category_label(c) for c in categories]
		self.cb_categories = wx.Choice(self, choices=cat_choices)
		if cat_choices:
			self.cb_categories.SetSelection(0)

		lbl_srv = wx.StaticText(self, label=_("&Available services and engines:"))
		self.lb_services = wx.ListBox(self, style=wx.LB_SINGLE)

		btn_sizer = wx.BoxSizer(wx.HORIZONTAL)
		self.btn_search = wx.Button(self, label=_("&Search"))
		self.btn_search.SetDefault()
		self.btn_close = wx.Button(self, wx.ID_CANCEL, label=_("Cl&ose"))
		btn_sizer.Add(self.btn_search, 0, wx.ALL, 5)
		btn_sizer.Add(self.btn_close, 0, wx.ALL, 5)

		main_sizer.Add(lbl_query, 0, wx.ALL | wx.EXPAND, 5)
		main_sizer.Add(self.txt_query, 0, wx.ALL | wx.EXPAND, 5)
		main_sizer.Add(lbl_cat, 0, wx.ALL | wx.EXPAND, 5)
		main_sizer.Add(self.cb_categories, 0, wx.ALL | wx.EXPAND, 5)
		main_sizer.Add(lbl_srv, 0, wx.ALL | wx.EXPAND, 5)
		main_sizer.Add(self.lb_services, 1, wx.ALL | wx.EXPAND, 5)
		main_sizer.Add(btn_sizer, 0, wx.ALIGN_RIGHT | wx.ALL, 5)

		self.SetSizer(main_sizer)
		self.txt_query.SetFocus()

		self.cb_categories.Bind(wx.EVT_CHOICE, self.on_category_change)
		self.btn_search.Bind(wx.EVT_BUTTON, self.on_execute_search)
		self.txt_query.Bind(wx.EVT_TEXT_ENTER, self.on_execute_search)
		self.lb_services.Bind(wx.EVT_LISTBOX_DCLICK, self.on_execute_search)

		self.update_services_list(0)

	@staticmethod
	def _category_label(cat):
		return CATEGORY_LABELS.get(cat.get("id", ""), cat.get("name", ""))

	def _service_label(self, srv):
		name = srv.get("name", "")
		if "{query}" not in srv.get("url_template", ""):
			return f"{name} - {_('opens home page')}"
		return name

	def on_category_change(self, event):
		self.update_services_list(self.cb_categories.GetSelection())
		event.Skip()

	def update_services_list(self, category_index):
		self.lb_services.Clear()
		categories = self.search_data.get("categories", [])
		if not (0 <= category_index < len(categories)):
			self.current_services = []
			return
		category = categories[category_index]
		self.current_services = category.get("services", [])
		for srv in self.current_services:
			self.lb_services.Append(self._service_label(srv))
		if self.current_services:
			self.lb_services.SetSelection(0)

	def on_execute_search(self, event):
		if self._submitted:
			return
		service_index = self.lb_services.GetSelection()
		if service_index == wx.NOT_FOUND or not (0 <= service_index < len(self.current_services)):
			ui.message(_("Select a valid search service."))
			return

		selected_service = self.current_services[service_index]
		url_template = selected_service.get("url_template", "")
		query_text = self.txt_query.GetValue().strip()
		needs_query = "{query}" in url_template

		if needs_query and not query_text:
			ui.message(_("Type a search term before searching."))
			return

		if needs_query:
			raw_query = query_text
			if selected_service.get("encoding") == "json":
				raw_query = json.dumps(query_text, ensure_ascii=False)[1:-1]
				encoded_query = urllib.parse.quote(raw_query, safe="")
			else:
				encoded_query = urllib.parse.quote_plus(raw_query)
			target_url = url_template.replace("{query}", encoded_query)
		else:
			target_url = url_template

		if urllib.parse.urlparse(target_url).scheme not in ("http", "https"):
			ui.message(_("The selected service has an invalid URL."))
			return

		self._submitted = True
		self.btn_search.Disable()
		if needs_query:
			ui.message(_("Opening search for {service}").format(service=selected_service.get("name", "")))
		else:
			ui.message(_("Opening the home page of {service}").format(service=selected_service.get("name", "")))

		browser_thread = threading.Thread(
			target=self._open_url, args=(target_url,), daemon=True
		)
		browser_thread.start()
		self.EndModal(wx.ID_OK)

	@staticmethod
	def _open_url(url):
		try:
			webbrowser.open_new_tab(url)
		except Exception:
			log.exception("AcademicSearch: erro ao abrir a URL no navegador")
			wx.CallAfter(ui.message, _("Could not open the browser."))
