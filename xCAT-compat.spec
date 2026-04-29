Summary: Compatibility files for provisioning older platforms with xCAT
Name: xCAT-compat
Version: %{?version:%{version}}%{!?version:%(cat Version)}
Release: %{?release:%{release}}%{!?release:snap%(date +"%Y%m%d%H%M")}
License: EPL
Group: Applications/System
Packager: VersatusHPC
Vendor: VersatusHPC
Prefix: /opt/xcat
BuildRoot: /var/tmp/%{name}-%{version}-%{release}-root
BuildArch: noarch

%description
Optional xCAT package containing netboot initrd files for legacy Ubuntu
ppc64el provisioning (14.04.x and 16.04.0-16.04.1).

These Ubuntu versions shipped server ISOs with a ppc64el initrd that
could not PXE boot. This package provides the netboot-capable initrd
files extracted from Canonical's official mini.iso images.

Install this package only if you need to provision Ubuntu 14.04 or
16.04.0-16.04.1 on ppc64el (POWER8+) systems via xCAT.

%prep

%build

%install
mkdir -p $RPM_BUILD_ROOT/opt/xcat/share/xcat/netboot/ubuntu/initrd
cp share/xcat/netboot/ubuntu/initrd/*.gz $RPM_BUILD_ROOT/opt/xcat/share/xcat/netboot/ubuntu/initrd/

%files
%defattr(-,root,root)
/opt/xcat/share/xcat/netboot/ubuntu/initrd/ubuntu14.04.1.ppc64el.gz
/opt/xcat/share/xcat/netboot/ubuntu/initrd/ubuntu14.04.2.ppc64el.gz
/opt/xcat/share/xcat/netboot/ubuntu/initrd/ubuntu14.04.3.ppc64el.gz
/opt/xcat/share/xcat/netboot/ubuntu/initrd/ubuntu14.04.4.ppc64el.gz
/opt/xcat/share/xcat/netboot/ubuntu/initrd/ubuntu16.04.ppc64el.gz
/opt/xcat/share/xcat/netboot/ubuntu/initrd/ubuntu16.04.1.ppc64el.gz
