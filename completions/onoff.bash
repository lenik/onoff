# bash completion for onoff, on, off, and onoff-img

_onoff_complete() {
    local cur prev
    cur="${COMP_WORDS[COMP_CWORD]}"
    prev="${COMP_WORDS[COMP_CWORD-1]}"

    case "$prev" in
        -o|--opt)
            return 0
            ;;
    esac

    if [[ "$cur" == -* ]]; then
        COMPREPLY=( $(compgen -W "-o --opt -q --quiet -v --verbose -h --help --version" -- "$cur") )
        return 0
    fi

    COMPREPLY=( $(compgen -f -- "$cur") )
}

_onoff_img_complete() {
    local cur prev
    cur="${COMP_WORDS[COMP_CWORD]}"
    prev="${COMP_WORDS[COMP_CWORD-1]}"

    case "$prev" in
        -O|--overlay-in)
            COMPREPLY=( $(compgen -d -- "$cur") )
            return 0
            ;;
        -u|--map-uid|-g|--map-gid|-b|--map-both)
            return 0
            ;;
    esac

    if [[ "$cur" == -* ]]; then
        COMPREPLY=( $(compgen -W "-f --fuse -r --read-only -s --sudo -t --use-rotmp -O --overlay-in -u --map-uid -g --map-gid -b --map-both -q --quiet -v --verbose -h --help --version" -- "$cur") )
        return 0
    fi

    if [[ "$COMP_CWORD" -eq 1 ]]; then
        COMPREPLY=( $(compgen -W "on off" -- "$cur") )
        return 0
    fi

    COMPREPLY=( $(compgen -f -- "$cur") )
}

complete -F _onoff_complete onoff on off 2>/dev/null || true
complete -F _onoff_img_complete onoff-img 2>/dev/null || true
