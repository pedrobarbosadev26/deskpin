# 🖥️ DeskPin

DeskPin is a simple and lightweight application built with Python and GTK 3, designed for Ubuntu. Its goal is to make it easier to find installed applications and create desktop shortcuts through an intuitive graphical interface, without the need to perform this process manually.

## ✨ Features

- Simple and intuitive graphical interface.
- Search for applications by name or keywords.
- Display original application icons.
- Support for native, Snap, and Flatpak applications.
- Automatic creation of desktop shortcuts.
- Automatic configuration of execution permissions.
- Protection against overwriting existing shortcuts.
- Integration with the Ubuntu application menu.

## 🚀 How to Run

**1. Prerequisites**

- Ubuntu.
- Python 3.
- GTK 3 and PyGObject.

**2. Install the dependencies**

```bash
sudo apt install python3-gi gir1.2-gtk-3.0
```

**3. Run the application**

Open the terminal in the project directory and run:

```bash
./run.sh
```

**4. Add the application to the Ubuntu menu (optional)**

```bash
./install.sh
```

Search for **DeskPin** in the Ubuntu application menu. The launcher uses the icon and code in this project directory. Run the installer again if you move the directory.

## 🗑️ Uninstall

Open a terminal in the project directory and run:

```bash
./uninstall.sh
```

This removes DeskPin from your Ubuntu application menu without sudo. It keeps the project files and any desktop shortcuts you created. To remove the source files too, delete the project directory after running the script.

## 📁 Project Structure

```text
deskpin/
├── app/
│   ├── __init__.py
│   ├── branding.py
│   ├── catalog.py
│   ├── shortcuts.py
│   └── window.py
├── assets/
│   └── deskpin.svg
├── tests/
│   └── test_app.py
├── main.py
├── run.sh
├── install.py
├── install.sh
├── uninstall.sh
└── README.md
```

The project follows a modular structure, with separate responsibilities for the graphical interface, application discovery, and shortcut management, making it easier to maintain and extend.