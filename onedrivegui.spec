%define sname	OneDriveGUI

Summary:	A simple GUI for OneDrive Linux client, with multi-account support
Name:	onedrivegui
Version:	2.4.0
Release:	1
License:	GPL-3.0-or-later
Group:	Graphical desktop/KDE
Url:		https://github.com/bpozdena/OneDriveGUI
Source0:	https://github.com/bpozdena/OneDriveGUI/archive/v%{version}/%{sname}-%{version}.tar.gz
Patch0:	onedrivegui-2.4.0-fix-python-shebang.patch
Patch1:	onedrivegui-2.4.0-fix-pyside6-deps.patch
#BuildRequires:	imagemagick
BuildRequires:	pkgconfig(python3)
BuildRequires:	python%{py_ver}dist(pip)
BuildRequires:	python%{py_ver}dist(pyproject-api)
BuildRequires:	python%{py_ver}dist(pyproject-metadata)
BuildRequires:	python%{py_ver}dist(pyside6)
BuildRequires:	python%{py_ver}dist(requests)
BuildRequires:	python%{py_ver}dist(setuptools)
BuildRequires:	python%{py_ver}dist(urllib3)
BuildArch:	noarch
Requires:		onedrive >= 2.5.11
Requires:		pyside6
Requires:		shiboken6
#Requires:	python%%{py_ver}dist(requests)
Requires:		python%{py_ver}dist(urllib3)

%description
A simple GUI for OneDrive Linux client, with multi-account support.
Feature highlights:
* Management and configuration of multiple OneDrive accounts.
* Asynchronous real-time monitoring of multiple OneDrive accounts.
* Setup wizard for easy OneDrive profile creation and import.
* Auto-sync on GUI startup.
* Support for GUI based login process.
* System tray (if supported by your desktop environment).
* Start minimized to tray/dock.
* Input validation to prevent configuration of incompatible OneDrive client
	options.
* Import and management of Business Shared Folders.
* Import and management of SharePoint Shared Libraries.
* ToolTips with brief explanation of various OneDrive Client configuration
	options.
* Prompt for re-sync authorization to prevent unexpected data loss.

%files
%license LICENSE
%{_bindir}/onedrive-gui
%{_datadir}/applications/%{sname}.desktop
%{_metainfodir}/io.github.bpozdena.%{name}.metainfo.xml
%{_iconsdir}/hicolor/*/apps/%{sname}.png
%{python_sitelib}/onedrive_gui/
%{python_sitelib}/onedrive_gui-%{version}.dist-info

#-----------------------------------------------------------------------------

%prep
%autosetup -p1 -n %{sname}-%{version}


%build
%py_build


%install
%py_install

# The setuptools puts images, metainfo and .deskop files in %%{python_sitelib}: 
# place them in their right places
# Icons
for d in 16 32 48 64 96 128 256
do
	install -dm 0755 %{buildroot}%{_iconsdir}/hicolor/${d}x${d}/apps
	cp src/onedrive_gui/resources/images/hicolor/${d}x${d}/apps/%{sname}.png \
		%{buildroot}%{_iconsdir}/hicolor/${d}x${d}/apps/
done

# Desktop file
install -dm 0755 %{buildroot}%{_datadir}/applications
cp src/onedrive_gui/resources/%{sname}.desktop %{buildroot}%{_datadir}/applications/

# Metainfo file
install -dm 0755 %{buildroot}%{_metainfodir}
cp src/onedrive_gui/resources/io.github.bpozdena.%{name}.metainfo.xml %{buildroot}%{_metainfodir}/

# Fix perms
chmod +x %{buildroot}%{python_sitelib}/onedrive_gui/%{sname}.py
