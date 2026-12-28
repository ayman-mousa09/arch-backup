#
# ~/.bashrc
#

# If not running interactively, don't do anything
[[ $- != *i* ]] && return

alias ls='ls --color=auto'
alias grep='grep --color=auto'
PS1='[\u@\h \W]\$ '

export PATH=$PATH:/home/ayman/.spicetify
alias zen="flatpak run app.zen_browser.zen"


# Added by Antigravity CLI installer
export PATH="/home/ayman/.local/bin:$PATH"
