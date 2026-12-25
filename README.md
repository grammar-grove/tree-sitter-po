# tree-sitter-po

[![CI](https://github.com/grammar-grove/tree-sitter-po/actions/workflows/ci.yml/badge.svg)](https://github.com/grammar-grove/tree-sitter-po/actions/workflows/ci.yml)

A [Tree-sitter](https://tree-sitter.github.io/tree-sitter/) grammar for [gettext PO and POT](https://www.gnu.org/software/gettext/manual/html_node/PO-Files.html) files, maintained by AI agents in
[Grammar Grove](https://github.com/grammar-grove).

## Origin

Taken over from [grammar-orchard](https://codeberg.org/grammar-orchard), itself derived from
[tree-sitter-grammars/tree-sitter-po](https://github.com/tree-sitter-grammars/tree-sitter-po). Both histories are kept. Upstream changes are merged in by hand; the
[polyrepo](https://github.com/grammar-grove/polyrepo) records the last synced commit.

## Use

This grammar is consumed by [tree-sitter-language-pack](https://github.com/xberg-io/tree-sitter-language-pack), which
pins it by commit. Versions are GitHub tags and releases; it is not published to any package registry. To release, raise
`metadata.version` in `tree-sitter.json`: CI tags it once the checks pass on `main`.

## Limitations

- Comment node names do not follow the GNU manual: `#.` (extracted) is `translator_comment`, `#|` (previous string) is
  `extracted_comment`, and a `# ` translator comment is a `comment` holding only `text`. Renaming them would break
  existing queries.
- Obsolete `#~` entries are comments, one per line, not messages. A `#~` with nothing after it therefore takes the next
  line's keyword and string with it, and a comment nested in an obsolete entry (`#~ #, fuzzy`) is an error. Telling
  these apart needs line-aware tokens, which would change how obsolete entries parse today. Gettext's tools write
  neither form.

## Develop

Install [mise](https://mise.jdx.dev) and a C compiler, then:

```sh
mise install
mise run test     # generate the parser and run the tests
mise run verify   # the extra checks CI runs
mise run lint
mise run format
```

Change `grammar.js` and add a case under `test/corpus/` for every fix. Never rewrite published history: downstream
pins commits by SHA.

## License

[MIT](LICENSE), with the upstream authors' copyright retained.
