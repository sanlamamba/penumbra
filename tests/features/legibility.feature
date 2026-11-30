Feature: Legibility
  Every theme variant is measured against its own surfaces with WCAG 2 contrast ratios: text and
  syntax colours on the background, the current line and the selection. Its syntax colours, and
  the colours that must never be confused (added and deleted, error and warning), stay far enough
  apart in OKLab. A variant that claims to be colour-blind safe keeps those distances under
  simulated protanopia, deuteranopia and tritanopia. A palette that breaks a rule generates
  nothing.

  Scenario: Every theme variant meets every rule
    Given every variant in palettes/variants/
    When they are checked
    Then none is refused

  Scenario: Text below 9:1 contrast is refused
    Given the "penumbra" palette
    And colour "corona" is "#6E7080"
    When the palette is checked
    Then it is refused with "role 'ui.text' contrast 3.42:1 is below 9:1"

  Scenario: A syntax colour below 6:1 contrast is refused
    Given the "penumbra" palette
    And colour "chromosphere" is "#A85050"
    When the palette is checked
    Then it is refused with "role 'syntax.variable' contrast 3.13:1 is below 6:1"

  Scenario: A comment below 5:1 contrast is refused
    Given the "penumbra" palette
    And colour "earthshine" is "#6E6A90"
    When the palette is checked
    Then it is refused with "role 'syntax.comment' contrast 3.29:1 is below 5:1"

  Scenario: Syntax colours closer than ΔE 10 are refused
    Given the "penumbra" palette
    And colour "horizon" is "#F47A75"
    When the palette is checked
    Then it is refused with "syntax colours 'chromosphere' and 'horizon' are only ΔE 1.1 apart, below 10"

  Scenario: Muted text below 4.5:1 contrast is refused
    Given the "penumbra" palette
    And colour "haze" is "#6E7080"
    When the palette is checked
    Then it is refused with "role 'ui.text_muted' contrast 3.42:1 is below 4.5:1"

  Scenario: Diff, status and link colours below 4.5:1 contrast are refused
    Given the "penumbra" palette
    And the variant points role "diff.deleted" at "dust"
    When the palette is checked
    Then it is refused with "role 'diff.deleted' contrast 2.78:1 is below 4.5:1"

  Scenario: Text below 7:1 on the current line is refused
    Given the "penumbra" palette
    And colour "twilight" is "#3A3A4A"
    When the palette is checked
    Then it is refused with "role 'ui.text' contrast 6.36:1 on ui.line_highlight is below 7:1"

  Scenario: A syntax colour below 4.5:1 on the current line is refused
    Given the "penumbra" palette
    And colour "twilight" is "#2A2A36"
    When the palette is checked
    Then it is refused with "role 'syntax.comment' contrast 4.48:1 on ui.line_highlight is below 4.5:1"

  Scenario: Text below 4.5:1 on the selection is refused
    Given the "penumbra" palette
    And colour "antumbra" is "#5A5A70"
    When the palette is checked
    Then it is refused with "role 'ui.text' contrast 3.83:1 on ui.selection is below 4.5:1"

  Scenario: Added and deleted closer than ΔE 15 are refused
    Given the "penumbra" palette
    And the variant points role "diff.added" at "horizon"
    When the palette is checked
    Then it is refused with "'diff.added' and 'diff.deleted' are only ΔE 10.4 apart, below 15"

  Scenario: Error and warning closer than ΔE 15 are refused
    Given the "penumbra" palette
    And the variant points role "status.warning" at "horizon"
    When the palette is checked
    Then it is refused with "'status.error' and 'status.warning' are only ΔE 10.4 apart, below 15"

  Scenario: A colour-blind safe claim that fails a simulation is refused
    Given the "penumbra" palette
    And the variant claims to be colour-blind safe
    When the palette is checked
    Then it is refused with "under protanopia, syntax colours 'aurora' and 'gold' are only ΔE 3.3 apart, below 6"
