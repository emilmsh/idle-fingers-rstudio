# Idle Fingers (RStudio)

A dark theme for **Positron** and **VS Code** that reproduces the *Idle Fingers* editor theme as it looks in RStudio.

![R code in Idle Fingers (RStudio)](images/preview.png)

## Why another Idle Fingers?

The colours are taken directly from the `idle_fingers.rstheme` file that ships with RStudio, and the theme is tuned so that R code is highlighted the way RStudio highlights it:

- `library`, `require`, `stop`, `tryCatch` and similar are orange like other keywords.
- Function calls, arguments and variable names are plain white.
- Operators such as `<-`, `|>`, `$` and `==` are steel blue.
- Brackets stay white. Positron's and VS Code's rainbow bracket colouring is neutralised.

The theme also colours the parts of the window around the editor: the Positron console, Variables, Plots and Data Explorer panes, and the terminal, which uses RStudio's ANSI palette.

## Install

**Positron:** search for "Idle Fingers (RStudio)" in the Extensions view (Open VSX).
**VS Code:** search for "Idle Fingers (RStudio)" in the Extensions view (Visual Studio Marketplace).

Then pick the theme with **Preferences: Color Theme** (`Ctrl+K Ctrl+T`, on macOS `Cmd+K Cmd+T`).

To switch between this dark theme and a light theme as your operating system switches, add this to your `settings.json`:

```json
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "Idle Fingers (RStudio)"
```

## Known differences from RStudio

- Indent guides are solid lines. RStudio draws them dotted, which VS Code and Positron themes cannot do.
- Commas are steel blue. Positron's R grammar tags commas as operators.
- RStudio has an optional setting, "Highlight R function calls". This theme follows RStudio's default, where the setting is off.

## Credits and licence

Idle Fingers began as a TextMate theme. It was later ported to the Ace editor, which RStudio uses. This extension reuses that colour palette and is not affiliated with or endorsed by Posit PBC.

Released under the MIT licence. See [LICENSE](LICENSE).
