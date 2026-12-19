"""GTK 3 interface for finding applications and creating shortcuts."""
from gi.repository import Gtk, GdkPixbuf, GLib
from .branding import APP_NAME, ICON_PATH
from .catalog import discover, search
from .shortcuts import copy_shortcut


class ShortcutWindow(Gtk.Window):
    def __init__(self):
        super().__init__(title=APP_NAME)
        self.set_default_size(780, 540)
        self.set_position(Gtk.WindowPosition.CENTER)
        self.set_icon_from_file(str(ICON_PATH))
        self.apps = []
        self.icons = {}

        header = Gtk.HeaderBar(title=APP_NAME,
                               subtitle="Application shortcuts", show_close_button=True)
        self.set_titlebar(header)
        refresh = Gtk.Button.new_from_icon_name("view-refresh-symbolic", Gtk.IconSize.BUTTON)
        refresh.set_tooltip_text("Refresh the application list")
        refresh.connect("clicked", self.reload)
        header.pack_end(refresh)

        layout = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        layout.set_border_width(18)
        self.add(layout)
        self.searchbar = Gtk.SearchEntry()
        self.searchbar.set_placeholder_text("Search applications, e.g. VS Code, IntelliJ, PyCharm")
        layout.pack_start(self.searchbar, False, False, 0)
        self.count = Gtk.Label(xalign=0)
        self.count.get_style_context().add_class("dim-label")
        layout.pack_start(self.count, False, False, 0)

        self.store = Gtk.ListStore(GdkPixbuf.Pixbuf, str, str, object)
        self.view = Gtk.TreeView(model=self.store)
        self.view.set_enable_search(False)
        self.view.set_headers_visible(True)
        icon_renderer = Gtk.CellRendererPixbuf()
        icon_renderer.set_property("xpad", 12)
        icon_renderer.set_property("ypad", 8)
        self.view.append_column(Gtk.TreeViewColumn("", icon_renderer, pixbuf=0))
        name_column = Gtk.TreeViewColumn("Application", Gtk.CellRendererText(), text=1)
        name_column.set_expand(True)
        self.view.append_column(name_column)
        filename_renderer = Gtk.CellRendererText()
        from gi.repository import Pango
        filename_renderer.set_property("ellipsize", Pango.EllipsizeMode.END)
        file_column = Gtk.TreeViewColumn("Shortcut file", filename_renderer, text=2)
        file_column.set_expand(True)
        self.view.append_column(file_column)
        scroll = Gtk.ScrolledWindow()
        scroll.set_shadow_type(Gtk.ShadowType.IN)
        scroll.add(self.view)
        layout.pack_start(scroll, True, True, 0)

        footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        self.selection_icon = Gtk.Image.new_from_icon_name("application-x-executable", Gtk.IconSize.DIALOG)
        footer.pack_start(self.selection_icon, False, False, 0)
        details = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=3)
        self.selected_name = Gtk.Label(label="Select an application", xalign=0)
        self.selected_name.set_ellipsize(Pango.EllipsizeMode.END)
        self.selected_file = Gtk.Label(label="No shortcut selected", xalign=0)
        self.selected_file.set_ellipsize(Pango.EllipsizeMode.END)
        self.selected_file.get_style_context().add_class("dim-label")
        details.pack_start(self.selected_name, False, False, 0)
        details.pack_start(self.selected_file, False, False, 0)
        footer.pack_start(details, True, True, 0)
        self.add_button = Gtk.Button(label="Add to Desktop")
        self.add_button.get_style_context().add_class("suggested-action")
        self.add_button.set_sensitive(False)
        footer.pack_end(self.add_button, False, False, 0)
        layout.pack_start(footer, False, False, 0)

        self.searchbar.connect("search-changed", self.populate)
        self.view.get_selection().connect("changed", self.on_selection)
        self.view.connect("row-activated", lambda *_: self.confirm_copy())
        self.add_button.connect("clicked", lambda *_: self.confirm_copy())
        self.reload()
        self.searchbar.grab_focus()

    def reload(self, *_):
        self.apps = discover()
        self.icons.clear()
        self.populate()

    def load_icon(self, app):
        if app.path not in self.icons:
            try:
                theme = Gtk.IconTheme.get_default()
                info = theme.lookup_by_gicon(app.icon, 32, Gtk.IconLookupFlags.FORCE_SIZE) if app.icon else None
                pixbuf = info.load_icon() if info else theme.load_icon("application-x-executable", 32, 0)
            except (GLib.Error, TypeError):
                pixbuf = None
            self.icons[app.path] = pixbuf
        return self.icons[app.path]

    def populate(self, *_):
        self.store.clear()
        matches = search(self.apps, self.searchbar.get_text())
        for app in matches:
            self.store.append([self.load_icon(app), app.name, app.path.name, app])
        if matches:
            label = "application" if len(matches) == 1 else "applications"
            self.count.set_text(f"{len(matches)} {label} found")
        else:
            self.count.set_text("No applications found.")

    def selected(self):
        model, row = self.view.get_selection().get_selected()
        return model[row][3] if row is not None else None

    def on_selection(self, *_):
        app = self.selected()
        self.add_button.set_sensitive(app is not None)
        if app:
            self.selected_name.set_text(app.name)
            self.selected_file.set_text(str(app.path))
            self.selected_file.set_tooltip_text(str(app.path))
            pixbuf = self.load_icon(app)
            if pixbuf:
                self.selection_icon.set_from_pixbuf(pixbuf)
            else:
                self.selection_icon.set_from_icon_name("application-x-executable", Gtk.IconSize.DIALOG)
        else:
            self.selected_name.set_text("Select an application")
            self.selected_file.set_text("No shortcut selected")
            self.selected_file.set_tooltip_text(None)
            self.selection_icon.set_from_icon_name("application-x-executable", Gtk.IconSize.DIALOG)

    def message(self, title, detail, kind=Gtk.MessageType.INFO):
        dialog = Gtk.MessageDialog(transient_for=self, modal=True,
                                   message_type=kind, buttons=Gtk.ButtonsType.OK,
                                   text=title)
        dialog.format_secondary_text(detail)
        dialog.run()
        dialog.destroy()

    def confirm_copy(self):
        app = self.selected()
        if app is None:
            return
        dialog = Gtk.MessageDialog(transient_for=self, modal=True,
                                   message_type=Gtk.MessageType.QUESTION,
                                   buttons=Gtk.ButtonsType.NONE,
                                   text=f"Add {app.name}?")
        dialog.format_secondary_text("A copy of the shortcut will be created on your desktop.")
        dialog.add_button("Cancel", Gtk.ResponseType.CANCEL)
        dialog.add_button("Add", Gtk.ResponseType.OK)
        response = dialog.run()
        dialog.destroy()
        if response != Gtk.ResponseType.OK:
            return
        try:
            result = copy_shortcut(app.path)
            detail = str(result.path)
            if not result.trusted:
                detail += "\n\nIf needed, right-click the shortcut and select Allow Launching."
            self.message("Shortcut created", detail)
        except FileExistsError:
            self.message("Shortcut already exists", "The existing shortcut was kept.", Gtk.MessageType.WARNING)
        except (OSError, ValueError, RuntimeError, GLib.Error) as error:
            self.message("Could not create the shortcut", str(error), Gtk.MessageType.ERROR)
