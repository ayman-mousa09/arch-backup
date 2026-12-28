#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

echo "Installing official packages..."
sudo pacman -Syu --needed - < pkglist/pkglist-repo.txt

if [ -s pkglist/pkglist-aur.txt ]; then
if ! command -v yay &>/dev/null && ! command -v paru &>/dev/null; then
echo "Installing yay..."
sudo pacman -S --needed --noconfirm git base-devel
git clone https://archlinux.org /tmp/yay
(cd /tmp/yay && makepkg -si --noconfirm)
rm -rf /tmp/yay
fi
AUR_HELPER=$(command -v paru || command -v yay)
echo "Installing AUR packages with $AUR_HELPER..."
$AUR_HELPER -S --needed - < pkglist/pkglist-aur.txt
fi

echo "Restoring configs..."
mkdir -p ~/.config
cp -r configs/{nvim,kitty,hypr,waybar,fish} ~/.config/ 2>/dev/null || true
cp configs/.bashrc configs/.zshrc ~/ 2>/dev/null || true

echo "Done! Review hardware-specific Hyprland settings (monitors/GPU) before rebooting."
