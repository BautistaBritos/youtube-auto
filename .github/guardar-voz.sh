# guardar-voz.sh id... : sube las voces terminadas de esos guiones (lo llama yt/tres/voz.py después de cada uno, así nadie espera a que termine toda la tanda)
R="${GITHUB_REF_NAME:?}"
git config user.name "render-bot"; git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
for id in "$@"; do git add "previews/tres/voz/$id"; done
git diff --cached --quiet && exit 0
git commit -q -m "Voces 3D [skip ci]"
for i in 1 2 3 4 5 6 7 8; do git fetch -q origin "$R" && git rebase -q --autostash -X theirs FETCH_HEAD && git push -q origin "HEAD:$R" && exit 0; git rebase --abort 2>/dev/null; sleep $((RANDOM % 9 + 2)); done
exit 1
