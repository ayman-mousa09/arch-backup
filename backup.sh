#!/usr/bin/env bash
set -e
cd ~/arch-backup

pacman -Qqen > pkglist/pkglist-repo.txt
pacman -Qqm > pkglist/pkglist-aur.txt

mkdir -p configs/.config
rsync -a --delete \
  --exclude="*Cache*" \
  --exclude="*cache*" \
  --exclude="Code/User/workspaceStorage" \
  --exclude="Code/User/globalStorage" \
  --exclude="google-chrome/" \
  --exclude="chromium/" \
  --exclude="BraveSoftware/" \
  --exclude="vivaldi/" \
  --exclude="thorium/" \
  --exclude="zen/" \
  --exclude="mozilla/" \
  --exclude="discord/" \
  --exclude="vesktop/" \
  --exclude="TelegramDesktop/" \
  --exclude="spotify/" \
  --exclude="Steam/" \
  --exclude="gh/" \
  --exclude="go/" \
  --exclude="rustup/" \
  --exclude="cargo/" \
  ~/.config/ configs/.config/

cp ~/.bashrc ~/.zshrc configs/ 2>/dev/null || true

git add .
git commit -m "Backup $(date +'%Y-%m-%d %H:%M')" || echo "No changes to commit."
git push
