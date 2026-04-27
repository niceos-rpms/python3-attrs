Name:           python3-attrs
Version:        24.2.0
Release:        1%{?dist}
Summary:        Attributes without boilerplate
Summary(ru):    Атрибуты без лишнего шаблонного кода
License:        MIT
URL:            https://pypi.python.org/pypi/attrs
Source0:        https://files.pythonhosted.org/packages/fc/0f/aafca9af9315aee06a89ffde799a10a582fe8de76c563ee80bbcdc08b3fb/attrs-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

Requires:       python3

%description
attrs is a Python library that helps you create classes with attributes without boilerplate. It provides a concise and
powerful API for defining attribute-based classes and includes many useful features.

%description -l ru
attrs — библиотека Python, упрощающая создание классов с атрибутами. Она уменьшает количество шаблонного кода,
предоставляет удобный синтаксис и набор полезных возможностей.

%prep
%autosetup -n attrs-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

%files
%{python3_sitelib}

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 24.2.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
