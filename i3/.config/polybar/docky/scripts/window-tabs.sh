#!/bin/sh
set -eu

render() {
    workspace=$(i3-msg -r -t get_workspaces | jq -r '.[] | select(.focused) | .name')
    i3-msg -r -t get_tree | jq -r --arg workspace "$workspace" '
        def children: .nodes[]?, .floating_nodes[]?;
        def descendants: recurse(children);
        def preferred_window:
            if .window != null then .
            else
                .focus[0] as $preferred
                | (first(children | select(.id == $preferred)) // first(children))
                | preferred_window
            end;
        def title:
            (.name // .window_properties.class // "Window")
            | gsub("[[:cntrl:]]"; " ") | gsub("%[{]"; "％{")
            | if length > 25 then .[:24] + "…" else . end;
        def button($active):
            "%{A1:i3-msg -q \"[con_id=\(.id)] focus\":}"
            + (if $active then "%{F#f5f5f5}" else "%{F#929292}" end)
            + title + "%{F-}%{A}";

        first(
            descendants | select(.type == "workspace" and .name == $workspace)
            | . as $workspace_node
            | ([descendants | select(.layout == "tabbed" and any(descendants; .focused))] | last) as $group
            | if $group != null then
                [$group.nodes[] | any(descendants; .focused) as $active | preferred_window | button($active)]
              else
                [$workspace_node | descendants | select(.window != null) | button(.focused)]
              end
            | join("%{F#626262} · %{F-}")
        ) // ""
    '
}

render
stdbuf -oL i3-msg -r -m -t subscribe '["window","workspace"]' |
while IFS= read -r event; do
    render
done
