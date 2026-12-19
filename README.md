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
/usr/bin/python3 main.py
```

**4. Add the application to the Ubuntu menu (optional)**

```bash
/usr/bin/python3 instalar.py
```

After this step, the application can be found and launched directly from the Ubuntu application menu, without using the terminal.

## 📁 Project Structure

```text
deskpin/
├── app/
│   ├── __init__.py
│   ├── catalog.py
│   ├── shortcuts.py
│   └── window.py
├── tests/
│   └── test_app.py
├── main.py
├── executar.sh
├── instalar.py
├── instalar.sh
└── README.md
```

The project follows a modular structure, with separate responsibilities for the graphical interface, application discovery, and shortcut management, making it easier to maintain and extend.