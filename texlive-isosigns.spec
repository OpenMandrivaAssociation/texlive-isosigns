%global tl_name isosigns
%global tl_revision 76196

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.1
Release:	%{tl_revision}.1
Summary:	ISO signs and colors according to the standards 7001, 7010 and 3864
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/isosigns
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/isosigns.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/isosigns.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package provides safety colors (ISO 3864), safety signs (ISO 7010),
and public information symbols (ISO 7001) from the ISO. It can be useful
when creating instructions for chemical or physical experiments. Note:
This is not an official package from ISO.

