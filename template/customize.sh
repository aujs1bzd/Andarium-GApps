[ "$BOOTMODE" = true ] || abort "Install from Magisk app"
[ "$API" = 37 ] && [ "$ARCH" = arm64 ] || abort "Android 17 ARM64 only"
getprop ro.product.device | grep -qi andarium || abort "Andarium only"
for pkg in com.google.android.gms com.android.vending com.google.android.gsf com.google.android.partnersetup; do
  if pm path "$pkg" 2>/dev/null | grep -q '^package:'; then
    abort "Existing package: $pkg. Use a clean profile."
  fi
done
ui_print "Checking MindTheGapps core files..."
(cd "$MODPATH" && sha256sum -c checksums.txt) || abort "Integrity check failed"
set_perm_recursive "$MODPATH/system" 0 0 0755 0644
ui_print "Experimental. If boot fails, use Andarium Safe Mode and remove Andarium GApps Lab."
