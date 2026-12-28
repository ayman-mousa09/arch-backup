#!/usr/bin/env bash
set -e
cd ~/arch-backup

pacman -Qqe > pkglist/pkglist-repo.txt
pacman -Qqm > pkglist/pkglist-aur.txt

rm -rf configs/* configs/.[!.]* 2>/dev/null || true
cp -r ~/.config/{nvim,kitty,hypr,waybar,fish} configs/ 2>/dev/null || true
cp ~/.bashrc ~/.zshrc configs/ 2>/dev/null || true

git add .
git commit -m "Backup $(date +'%Y-%m-%d %H:%M')" || echo "No changes to commit."
git push
