#!/usr/bin/env bash
set -euo pipefail

# Validate the Lean corpus and audit stamp
# ----------------------------------------
# Usage: scripts/gate.sh [--clean [rev] | --partial <base tree> <tree>]
# Environment: LEAN_NUM_THREADS caps Lake's parallel compiles and the kernel
# replay's parallel modules (default 4).
#
# No arguments validate the working tree. Clean mode archives a committed
# revision (HEAD by default), fetches its binary cache, and hands that
# independent checkout to the revision's own launcher and then to its own
# self-test harness, which reruns the refusal suite there.
#
# `--partial` is for work in progress. Everything runs as with no arguments
# but the kernel replay, which takes only the modules whose source differs
# between two lean/ trees: the base, one that passed a full replay before,
# and the tree this run names, which must be the one given. Its last line
# says "partial" and names no tree, so it is never the gate of a commit.
# Where the two trees cannot be compared, the replay is the full one and the
# run ends as a run with no arguments does.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
LEAN_DIR="$(dirname "$SCRIPT_DIR")"

# Lake compiles one module per worker thread of its Lean runtime, sized by
# this variable; at one thread per CPU a full build can take most of a
# machine's memory.
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-4}"

# Refuse a thread cap that is not a positive whole number before any
# Lake command.
if ! [[ "$LEAN_NUM_THREADS" =~ ^[1-9][0-9]*$ ]]; then
    echo "Error: LEAN_NUM_THREADS must be a positive whole number, not '$LEAN_NUM_THREADS'." >&2
    exit 2
fi

# Scratch files of the checks below, a clean copy among them, removed when the
# launcher ends.
GATE_WORK="$(mktemp -d)"
trap 'rm -rf -- "$GATE_WORK"' EXIT

# The names the gate admits at the top of lean/. Only these may be tracked
# there. Names are compared byte for byte, and nothing asks what a name would
# resolve to on some disk: a folder that a disk folds into .lake, a
# lakefile.lean or anything else new is refused until this list changes with
# it.
ADMITTED_NAMES=(.gitignore Audit Collatz Manifest.json README.md lake-manifest.json
    lakefile.toml lean-toolchain scripts)

# Print the first component of the first path on standard input, each path
# ended by a NUL byte, that is not an admitted name.
first_unadmitted() {
    local path name admitted
    while IFS= read -r -d '' path; do
        name="${path%%/*}"
        for admitted in "${ADMITTED_NAMES[@]}"; do
            [[ "$name" == "$admitted" ]] && continue 2
        done
        printf '%s\n' "$name"
        return
    done
}

# Refuse a symbolic link anywhere in the Lean project at $1 outside its build
# folder. The gate reads sources as files: a link's target can lie outside
# what a reviewer reads, and Lake and the audit follow one.
refuse_links() {
    local link
    link="$(cd "$1" && find . -path ./.lake -prune -o -type l -print -quit)"
    if [[ -n "$link" ]]; then
        echo "Error: lean/ holds a symbolic link (${link#./}); the gate reads sources as files and refuses links." >&2
        exit 1
    fi
}

# What the gate compiles is, byte for byte, what is tracked. Three rules make
# that so: one on names, one on a clean copy, one on a checkout.
#
# Names. Every tracked path under lean/ is made only of the bytes
# A-Z a-z 0-9 . _ / -, and no two are equal ignoring ASCII case. Two names
# that a disk folds together leave one file where two are tracked, and the
# text a reader finds at a module's path need not be the text compiled. Bytes
# are compared, and ignoring case maps A-Z to a-z and nothing else. $1 is a
# file of the tracked paths, each ended by a NUL byte.
refuse_names() {
    local path twin first='' second=''
    # The dash stands last and after a plain character: after an octal escape
    # the system's tr on macOS does not read it as itself.
    if [[ "$(LC_ALL=C tr -d '\000A-Za-z0-9._/-' <"$1" | wc -c | tr -d ' ')" != 0 ]]; then
        while IFS= read -r -d '' path; do
            [[ "$(printf '%s' "$path" | LC_ALL=C tr -d 'A-Za-z0-9._/-' | wc -c | tr -d ' ')" == 0 ]] || break
        done <"$1"
        echo "Error: lean/$path has a byte outside A-Z a-z 0-9 . _ / - in its name." >&2
        exit 1
    fi
    twin="$(LC_ALL=C tr 'A-Z\000' 'a-z\n' <"$1" | LC_ALL=C sort | LC_ALL=C uniq -d | sed -n '1p')"
    if [[ -n "$twin" ]]; then
        while IFS= read -r -d '' path; do
            # shellcheck disable=SC2018,SC2019  # ASCII letters alone, by the rule
            [[ "$(printf '%s' "$path" | LC_ALL=C tr 'A-Z' 'a-z')" == "$twin" ]] || continue
            if [[ -z "$first" ]]; then
                first="$path"
            else
                second="$path"
                break
            fi
        done <"$1"
        echo "Error: lean/$first and lean/$second differ only in case." >&2
        exit 1
    fi
}

# A clean copy. `git archive` obeys attributes: `export-subst` rewrites a
# file's text and `export-ignore` leaves a file out, so the unpacked copy need
# not be the committed text. Every entry of the revision's listing under lean/
# must be a regular file, the unpacked file at its path must hash, without
# filters, to the entry's blob, and the copy must hold as many files as the
# listing has entries. $1 is the checkout's lean/ and $2 the revision; the
# copy is the current folder. The names have passed the rule above, so each
# listed path is one line.
refuse_altered_copy() {
    local mode kind blob path entry plain unpacked tracked
    git -C "$1" ls-tree -r -z "$2" | tr '\0' '\n' >"$GATE_WORK/entries"
    : >"$GATE_WORK/paths"
    while read -r mode kind blob path; do
        if [[ "$kind" != blob || ("$mode" != 100644 && "$mode" != 100755) ]]; then
            echo "Error: lean/$path is tracked as something other than a regular file." >&2
            exit 1
        fi
        if [[ ! -f "$path" ]]; then
            echo "Error: lean/$path in the clean copy is not the committed text." >&2
            exit 1
        fi
        printf '%s/%s\n' "$PWD" "$path" >>"$GATE_WORK/paths"
    done <"$GATE_WORK/entries"
    git -C "$1" hash-object --no-filters --stdin-paths <"$GATE_WORK/paths" >"$GATE_WORK/plain"
    paste "$GATE_WORK/entries" "$GATE_WORK/plain" >"$GATE_WORK/hashes"
    while IFS=$'\t' read -r entry path plain; do
        if [[ "$plain" != "${entry##* }" ]]; then
            echo "Error: lean/$path in the clean copy is not the committed text." >&2
            exit 1
        fi
    done <"$GATE_WORK/hashes"
    unpacked="$(find . -type f | wc -l | tr -d ' ')"
    tracked="$(wc -l <"$GATE_WORK/entries" | tr -d ' ')"
    if [[ "$unpacked" != "$tracked" ]]; then
        echo "Error: the clean copy of lean/ holds $unpacked files where the revision tracks $tracked." >&2
        exit 1
    fi
}

# A checkout. An attribute or a setting can have Git write a file to disk
# with other bytes than its blob holds and still call the file unmodified:
# `ident` expands a keyword, a conversion of line ends rewrites every line. So
# nothing here is taken on Git's word. For every entry of the index under
# lean/, with B its blob, N the file hashed without filters and F the file
# hashed with its path's filters, each hash from one process over all paths:
#
#   N = B                      the tracked text
#   N != B and F = B           refused: Git would call the file unmodified
#   N != B, F != B, F != N     refused: neither tracked nor what Git would store
#   N != B and F = N           an edit not yet staged: counted, not refused
#   no file at the path        counted as an edit
#
# Before any hash, every entry must be a regular file, mode 100644 or 100755,
# as a clean copy's must: where the machine writes links as plain files
# (`core.symlinks false`), a tracked link is a plain file on disk, and the
# refusal of links above sees none.
#
# Sets EDITED to the number of tracked files counted as edited. The names have
# passed the rule above, so each path is one line. $1 is the path of lean/ from
# the top of the checkout: Git reads a path on standard input from there, not
# from the current folder.
count_edits() {
    local mode blob path plain filtered
    git ls-files -s -z | tr '\0' '\n' >"$GATE_WORK/entries"
    : >"$GATE_WORK/present"
    : >"$GATE_WORK/paths"
    : >"$GATE_WORK/edited"
    while read -r mode _ _ path; do
        if [[ "$mode" != 100644 && "$mode" != 100755 ]]; then
            echo "Error: lean/$path is tracked as something other than a regular file." >&2
            exit 1
        fi
    done <"$GATE_WORK/entries"
    while read -r _ blob _ path; do
        if [[ -f "$path" ]]; then
            printf '%s\t%s\n' "$blob" "$path" >>"$GATE_WORK/present"
            printf '%s%s\n' "$1" "$path" >>"$GATE_WORK/paths"
        else
            printf '%s\n' "$path" >>"$GATE_WORK/edited"
        fi
    done <"$GATE_WORK/entries"
    git hash-object --no-filters --stdin-paths <"$GATE_WORK/paths" >"$GATE_WORK/plain"
    git hash-object --stdin-paths <"$GATE_WORK/paths" >"$GATE_WORK/filtered"
    paste "$GATE_WORK/present" "$GATE_WORK/plain" "$GATE_WORK/filtered" >"$GATE_WORK/hashes"
    while IFS=$'\t' read -r blob path plain filtered; do
        if [[ "$plain" == "$blob" ]]; then
            continue
        fi
        if [[ "$filtered" == "$blob" ]]; then
            echo "Error: lean/$path is not the text git tracks, though git reports it unmodified." >&2
            exit 1
        fi
        if [[ "$filtered" != "$plain" ]]; then
            echo "Error: lean/$path is neither the text git tracks nor what git would store for it; an attribute or a setting converts it." >&2
            exit 1
        fi
        printf '%s\n' "$path" >>"$GATE_WORK/edited"
    done <"$GATE_WORK/hashes"
    EDITED="$(LC_ALL=C sort -u "$GATE_WORK/edited" | wc -l | tr -d ' ')"
}

# The tree the verdict's line names, when there is one.
TREE=''
MODE=in-place
PARTIAL_BASE=''
PARTIAL_TREE=''
USAGE='Usage: scripts/gate.sh [--clean [rev] | --partial <base tree> <tree>]'
TREE_ID='^[0-9a-f]{40,64}$'
if [[ "${1:-}" == "--partial" ]]; then
    if [[ "$#" -ne 3 || ! "$2" =~ $TREE_ID || ! "$3" =~ $TREE_ID ]]; then
        echo "$USAGE" >&2
        exit 2
    fi
    PARTIAL_BASE="$2"
    PARTIAL_TREE="$3"
elif [[ "$#" -gt 0 ]]; then
    MODE=clean
    if [[ "$1" != "--clean" || "$#" -gt 2 || "${2:-HEAD}" == -* ]]; then
        echo "$USAGE" >&2
        exit 2
    fi
    SOURCE_DIR="$LEAN_DIR"
    REV="$(git -C "$SOURCE_DIR" rev-parse --verify --end-of-options "${2:-HEAD}^{commit}")"
    # The revision's names are judged from its own listing, before anything is
    # unpacked: two names that a disk folds together would hide one another
    # once unpacked.
    git -C "$SOURCE_DIR" ls-tree -z --name-only "$REV" >"$GATE_WORK/top"
    git -C "$SOURCE_DIR" ls-tree -r -z --name-only "$REV" >"$GATE_WORK/names"
    # The build and the kernel replay take as given the built file of every
    # module outside the corpus, and Lake keeps those under .lake: a revision
    # that tracks anything there is refused. The name is matched in any case,
    # as a disk that ignores case would.
    if grep -qxF '.lake' < <(LC_ALL=C tr 'A-Z\000' 'a-z\n' <"$GATE_WORK/top"); then
        echo "Error: the revision tracks files under lean/.lake; built files are never committed." >&2
        exit 1
    fi
    if grep -qxF 'lakefile.lean' < <(tr '\0' '\n' <"$GATE_WORK/top"); then
        echo "Error: lean/lakefile.lean is refused; lakefile.toml configures the project." >&2
        exit 1
    fi
    UNADMITTED="$(first_unadmitted <"$GATE_WORK/top")"
    if [[ -n "$UNADMITTED" ]]; then
        echo "Error: lean/$UNADMITTED is not one of the names the gate admits at the top of lean/." >&2
        exit 1
    fi
    refuse_names "$GATE_WORK/names"
    # The tree the verdict's line names: the revision's own lean/.
    PREFIX="$(git -C "$SOURCE_DIR" rev-parse --show-prefix)"
    TREE="$(git -C "$SOURCE_DIR" rev-parse --verify --end-of-options "$REV:${PREFIX%/}")"
    # Archive from lean/ so the extracted project has no extra path prefix.
    # Write the archive first: tar may stop at its end marker before Git has
    # written the padding, giving Git SIGPIPE under pipefail on macOS.
    git -C "$SOURCE_DIR" archive --format=tar --output="$GATE_WORK/project.tar" "$REV"
    mkdir "$GATE_WORK/project"
    tar -xf "$GATE_WORK/project.tar" -C "$GATE_WORK/project"
    LEAN_DIR="$GATE_WORK/project"
fi

# Lake resolves this project and its generated manifest from lean/.
cd "$LEAN_DIR"

# Lake prefers lakefile.lean when both lakefiles exist, and the self-test stamp
# binds lakefile.toml alone.
if [[ -e lakefile.lean ]]; then
    echo "Error: lean/lakefile.lean is refused; lakefile.toml configures the project." >&2
    exit 1
fi
# Nothing under lean/ is a repository of its own. A `.git` entry there, a
# folder or a file that names one, has Git answer for another repository or
# for none: the launcher would take a checkout for no checkout, or not see the
# files below the entry, and judge nothing that is tracked.
REPOSITORY="$(find . -path ./.lake -prune -o -iname .git -print -quit)"
if [[ -n "$REPOSITORY" ]]; then
    echo "Error: lean/ holds a .git entry (${REPOSITORY#./}); nothing under lean/ is a repository of its own." >&2
    exit 1
fi
# The tracked files are judged in a checkout. A clean copy is judged from its
# revision's listing, and outside a checkout nothing is tracked.
CHECKOUT=no
if [[ "$MODE" == in-place && "$(git rev-parse --is-inside-work-tree 2>/dev/null)" == true ]]; then
    CHECKOUT=yes
fi
# In a checkout, no file under Lake's folder may be tracked, for the reason
# given above for a revision. The match ignores case: on a disk that does, a
# tracked .LAKE is written into .lake.
if [[ "$CHECKOUT" == yes && -n "$(git ls-files -- ':(icase).lake')" ]]; then
    echo "Error: files under lean/.lake are tracked; built files are never committed." >&2
    exit 1
fi
refuse_links .
# What the verdict's line says of a checkout. Two counts, both under lean/
# outside the build folder: tracked files edited and not yet staged, and files
# Git does not track, ignored ones included, since Lake compiles a source
# whether or not Git ignores it. With both at zero the gate runs on the
# tracked text, and the line names the tree it judged: the id of lean/ in the
# index this launcher was given. "Tracked" means that index, which can hold
# staged work no commit has, so the id is what says which commit was gated:
# the gate is the gate of a commit when the id is that commit's lean/ tree.
EDITED=0
UNTRACKED=0
if [[ "$MODE" == clean ]]; then
    refuse_altered_copy "$SOURCE_DIR" "$REV"
elif [[ "$CHECKOUT" == yes ]]; then
    # Every tracked name at the top of lean/ is an admitted one: this is the
    # rule that closes the kind, and the two above keep their own messages for
    # the cases they name.
    git ls-files -z >"$GATE_WORK/names"
    UNADMITTED="$(first_unadmitted <"$GATE_WORK/names")"
    if [[ -n "$UNADMITTED" ]]; then
        echo "Error: lean/$UNADMITTED is not one of the names the gate admits at the top of lean/." >&2
        exit 1
    fi
    # An index in the middle of a merge has no tree to name, and lists a path
    # once for each side.
    if [[ -n "$(git ls-files -u -- . | sed -n '1p')" ]]; then
        echo "Error: the index has unmerged entries under lean/; the gate names the tree it judges and cannot." >&2
        exit 1
    fi
    refuse_names "$GATE_WORK/names"
    PREFIX="$(git rev-parse --show-prefix)"
    count_edits "$PREFIX"
    UNTRACKED="$(git ls-files -z --others -- . ':(exclude).lake' | tr -cd '\000' | wc -c | tr -d ' ')"
    if [[ "$EDITED" == 0 && "$UNTRACKED" == 0 ]]; then
        TREE="$(git write-tree ${PREFIX:+--prefix="$PREFIX"})"
        # A file added with intent to add is in the index and not in its tree:
        # the tree must hold every file the index lists.
        LISTED="$(tr -cd '\000' <"$GATE_WORK/names" | wc -c | tr -d ' ')"
        HELD="$(git ls-tree -r --full-tree --name-only "$TREE" | wc -l | tr -d ' ')"
        if [[ "$HELD" != "$LISTED" ]]; then
            echo "Error: the tree of lean/ holds $HELD files where the index lists $LISTED; the gate names the tree it judges and cannot." >&2
            exit 1
        fi
    fi
fi

# Three files decide what Lake and the toolchain do before any check of the
# audit can run: Lake reads the manifest, and runs the configuration of every
# package it names, when it loads the project for its first command. So each
# is admitted here, before the first call of Lake or of the toolchain, and in
# clean mode before the cache is fetched, which is itself a call of Lake. A
# change to any of the three is a change to this launcher.
#
# The toolchain file is exactly the admitted name and one line break. The file
# is read by elan, and what elan makes of a second line or of other white
# space is not this launcher's to guess.
ADMITTED_TOOLCHAIN='leanprover/lean4:v4.34.1'
if ! printf '%s\n' "$ADMITTED_TOOLCHAIN" | cmp -s - lean-toolchain; then
    echo "Error: lean/lean-toolchain is not the toolchain the gate admits ($ADMITTED_TOOLCHAIN)." >&2
    exit 1
fi
# A caller's ELAN_TOOLCHAIN outranks the toolchain file, so it is held to the
# same name. Inside `lake env` elan sets it to the name it resolved.
if [[ -n "${ELAN_TOOLCHAIN+set}" && "$ELAN_TOOLCHAIN" != "$ADMITTED_TOOLCHAIN" ]]; then
    echo "Error: ELAN_TOOLCHAIN is set to '$ELAN_TOOLCHAIN', not the toolchain the gate admits ($ADMITTED_TOOLCHAIN)." >&2
    exit 1
fi
# The lakefile, its comments and blank lines aside, is exactly the text below,
# with any commit for Mathlib: the manifest's digest fixes the commit Lake
# builds from. Anything else in it changes what the build does or where its
# files go: an option for the compiler, however its key is spelled, a build
# folder, another library, another requirement. It is refused until this text
# changes with it.
ADMITTED_LAKEFILE='name = "Collatz"
defaultTargets = ["Collatz", "audit"]
[leanOptions]
autoImplicit = false
[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "<commit>"
[[lean_lib]]
name = "Collatz"
globs = ["Collatz.+"]
[[lean_lib]]
name = "CollatzAudit"
globs = ["Audit.+"]
[[lean_exe]]
name = "audit"
root = "Audit.Main"
supportInterpreter = true'
ACTUAL_LAKEFILE="$(grep -vE '^[[:space:]]*(#.*)?$' lakefile.toml \
    | sed -E 's/^rev = "[0-9a-f]{40}"$/rev = "<commit>"/' || true)"
if [[ "$ACTUAL_LAKEFILE" != "$ADMITTED_LAKEFILE" ]]; then
    echo "Error: lean/lakefile.toml is not the configuration the gate admits:" >&2
    diff <(printf '%s\n' "$ADMITTED_LAKEFILE") <(printf '%s\n' "$ACTUAL_LAKEFILE") >&2 || true
    exit 1
fi
# The manifest is admitted by the SHA-256 of its bytes, computed as the
# self-test's digest is. That closes the kind and not a field: an entry of
# another type, a packages folder elsewhere, a subfolder, a configuration
# file, or anything else Lake reads from it.
ADMITTED_MANIFEST='53eaea6e060cee9d4c16f70f4dd439ba77c4dfc56c14c4b2ca9b85e6cbdcf3e4'
if command -v shasum >/dev/null 2>&1; then
    SHA256=(shasum -a 256)
else
    SHA256=(sha256sum)
fi
ACTUAL_MANIFEST="$("${SHA256[@]}" lake-manifest.json 2>/dev/null | cut -d' ' -f1 || true)"
if [[ "$ACTUAL_MANIFEST" != "$ADMITTED_MANIFEST" ]]; then
    echo "Error: lean/lake-manifest.json is not the manifest the gate admits; a pin moves only with a change to the launcher." >&2
    exit 1
fi

if [[ "$MODE" == clean ]]; then
    # A clean archive has no compiled dependencies: fetch them before building.
    lake exe cache get
fi
if [[ ! -f .lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean &&
    ! -f .lake/packages/mathlib/.lake/build/lib/Mathlib.olean ]]; then
    echo "Error: Mathlib binary cache is missing; run 'lake exe cache get' from lean/." >&2
    echo "Refusing to run 'lake build' because it may build Mathlib from source." >&2
    exit 1
fi

# Clean mode keeps the cache check above, which older launchers lack, and
# then lets the archived revision decide: its own launcher validates the
# tree in place and its own harness reruns the refusal suite.
if [[ "$MODE" == clean ]]; then
    bash scripts/gate.sh
    bash scripts/audit_selftest.sh
    echo "Lean clean gate passed on tree $TREE."
    exit 0
fi

# What a corpus source may hold is checked before any of them is compiled:
# code that a source runs while it is compiled could change that source, the
# audit or a built file before a later check looks. So the audit is built
# first and alone, from Audit/, and its source pass reads every corpus file
# with Lean's own parser. It refuses a command, an option or an attribute
# that is not on its list, an `example` among them, since it leaves no
# declaration for the audit or the kernel replay; and each listed form
# through which a proof or a term runs code written in the file.
#
# The launcher does not take the audit's exit status alone: each pass must end
# with its own verdict line, counts and all, so an audit that ends early
# without a verdict fails the gate. The check shows that the audit spoke, not
# that nothing made it speak: code that could end the audit could print the
# line first, and what keeps such code out is the source pass.
AUDIT_LOG="$GATE_WORK/audit.log"
BUILD_LOG="$GATE_WORK/build.log"
lake build audit
lake exe audit --sources | tee "$AUDIT_LOG"
VERDICT="$(tail -n 1 "$AUDIT_LOG")"
SOURCES_PASS='^read ([0-9]+) of ([0-9]+) sources in [0-9]+ import environments, [0-9]+ commands: SOURCES PASS$'
if ! [[ "$VERDICT" =~ $SOURCES_PASS && "${BASH_REMATCH[1]}" == "${BASH_REMATCH[2]}" ]]; then
    echo "Error: the audit's source pass ended without its verdict line." >&2
    exit 1
fi

# A `sorry` leaves an axiom for the audit to refuse and a warning in the
# build's log, which is checked as well. Lake replays the saved warnings of
# up-to-date modules, so every build reports each one.
lake build 2>&1 | tee "$BUILD_LOG"
if grep -F 'declaration uses ' "$BUILD_LOG" >&2; then
    echo "Error: the build reports a declaration that uses sorry." >&2
    exit 1
fi
lake exe audit --check | tee "$AUDIT_LOG"
VERDICT="$(tail -n 1 "$AUDIT_LOG")"
AUDIT_PASS='^audited [0-9]+ constants in [0-9]+ modules, [0-9]+ claims, [0-9]+ compiler axioms: AUDIT PASS$'
if ! [[ "$VERDICT" =~ $AUDIT_PASS ]]; then
    echo "Error: the audit ended without its verdict line." >&2
    exit 1
fi

STAMP="$LEAN_DIR/scripts/selftest.stamp"
if [[ ! -f "$STAMP" ]]; then
    echo "Error: no audit self-test stamp; run scripts/audit_selftest.sh." >&2
    exit 1
fi

EXPECTED_DIGEST="$(<"$STAMP")"
ACTUAL_DIGEST="$("$LEAN_DIR/scripts/selftest_digest.sh")"
if [[ "$ACTUAL_DIGEST" != "$EXPECTED_DIGEST" ]]; then
    echo "Error: audit self-test stamp is stale; run scripts/audit_selftest.sh." >&2
    exit 1
fi

# The kernel check of the build above is one that an option, or code that
# runs while a file is compiled, can switch off, and the audit reads the built
# environment without asking the kernel again. The source pass refuses both,
# by lists; the replay does not rest on a list. The toolchain's checker
# replays every built module of the corpus and of the audit library, found by
# name prefix and not by a list of sources, so that nothing built is left out:
# it sends each module's declarations to the kernel in the environment of that
# module's imports, and honours no option of a source. It replays one module
# per worker thread, under the build's cap.
#
# A partial replay takes only the modules whose source differs between the
# base tree and the tree this run named, read from Git as the difference of
# the two. Every other module is not replayed, whatever changed its built
# file: an import, a source changed and changed back, a build folder copied
# or cleaned. For those the kernel's check is the build's own, and that it
# was on rests on the source pass's lists, which the replay exists to back
# up. So a partial pass is never more than the source pass and the build for
# the modules it skips.
#
# It is taken only when this run named a tree, that tree is the one the
# caller gave, Git holds the base, and none of the gate's own files differs
# between the two: a pin file, or anything under Audit/ or scripts/, whose
# lists every module that is not replayed rests on. Else the replay is the
# full one. The trees are lean/ itself, so their paths are given from the top
# and not from this folder.
REPLAY=full
if [[ -n "$PARTIAL_BASE" && -n "$TREE" && "$TREE" == "$PARTIAL_TREE" ]] \
    && git cat-file -e "$PARTIAL_BASE^{tree}" 2>/dev/null \
    && git diff-tree --quiet "$PARTIAL_BASE" "$TREE" -- \
        ':(top)lean-toolchain' ':(top)lake-manifest.json' ':(top)lakefile.toml' \
        ':(top)Audit' ':(top)scripts'; then
    REPLAY=partial
fi
if [[ "$REPLAY" == partial ]]; then
    git diff-tree -r -z --name-only --no-renames --diff-filter=d \
        "$PARTIAL_BASE" "$TREE" -- ':(top)Collatz' \
        | tr '\0' '\n' | sed -n 's/\.lean$//p' >"$GATE_WORK/changed"
    # A source's path names its module part for part only when each part is a
    # plain name: Lake calls Collatz/A.B.lean the module Collatz.«A.B», which
    # is not Collatz.A.B, the module of Collatz/A/B.lean. A changed source of
    # any other shape gets the full replay.
    PLAIN_PATH='^[A-Za-z_][A-Za-z0-9_]*(/[A-Za-z_][A-Za-z0-9_]*)*$'
    if LC_ALL=C grep -qvE "$PLAIN_PATH" "$GATE_WORK/changed"; then
        REPLAY=full
    fi
fi
CHECKER="$(lean --print-prefix)/bin/leanchecker"
if [[ "$REPLAY" == partial ]]; then
    tr '/' '.' <"$GATE_WORK/changed" >"$GATE_WORK/modules"
    CHANGED=()
    while IFS= read -r module; do
        CHANGED+=("$module")
    done <"$GATE_WORK/modules"
    git ls-tree -r --full-tree --name-only "$TREE" -- Collatz Audit \
        | sed -n '/\.lean$/p' >"$GATE_WORK/sources"
    MODULES="$(wc -l <"$GATE_WORK/sources" | tr -d ' ')"
    if [[ "${#CHANGED[@]}" -gt 0 ]]; then
        lake env "$CHECKER" "${CHANGED[@]}"
    fi
else
    lake env "$CHECKER" Collatz Audit
fi

# The verdict says what was judged. Outside a checkout there is no index and
# no tree to name, and the line says only that what is on disk passed. After a
# partial replay the line says so and names no tree: it is not a full verdict.
if [[ "$REPLAY" == partial ]]; then
    echo "Lean gate passed, replay partial: ${#CHANGED[@]} of $MODULES modules."
elif [[ -n "$TREE" ]]; then
    echo "Lean gate passed on tree $TREE."
elif [[ "$CHECKOUT" == yes ]]; then
    echo "Lean gate passed, not on the tracked text: $EDITED tracked files edited, $UNTRACKED untracked."
else
    echo "Lean gate passed."
fi
