Feature: Legibility
  Every theme variant in palettes/ is measured against its own background with WCAG 2 contrast
  ratios, and its syntax colours stay far enough apart in OKLab to tell small tokens apart.
  A palette that breaks a rule generates nothing.

  Scenario: Every theme variant meets every rule
    Given every palette in palettes/
    When they are checked
    Then none is refused

  Scenario: Text below 9:1 contrast is refused
    Given the "penumbra-eclipse" palette
    And colour "corona" is "#6E7080"
    When the palette is checked
    Then it is refused with "role 'ui.text' contrast 3.42:1 is below 9:1"

  Scenario: A syntax colour below 6:1 contrast is refused
    Given the "penumbra-eclipse" palette
    And colour "chromosphere" is "#A85050"
    When the palette is checked
    Then it is refused with "role 'syntax.variable' contrast 3.13:1 is below 6:1"

  Scenario: A comment below 5:1 contrast is refused
    Given the "penumbra-eclipse" palette
    And colour "earthshine" is "#6E6A90"
    When the palette is checked
    Then it is refused with "role 'syntax.comment' contrast 3.29:1 is below 5:1"

  Scenario: Syntax colours closer than ΔE 10 are refused
    Given the "penumbra-eclipse" palette
    And colour "horizon" is "#F47A75"
    When the palette is checked
    Then it is refused with "syntax colours 'chromosphere' and 'horizon' are only ΔE 1.1 apart, below 10"
