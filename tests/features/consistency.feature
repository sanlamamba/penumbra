Feature: Consistency
  Every theme variant defines the same roles, each pointing at one of its own colours, so a
  meaning never changes between variants. A palette that breaks a rule generates nothing.

  Background:
    Given the "penumbra-eclipse" palette

  Scenario: A light appearance is accepted
    Given the appearance is "light"
    When the palette is checked
    Then it is accepted

  Scenario: An appearance other than dark or light is refused
    Given the appearance is "dim"
    When the palette is checked
    Then it is refused with "appearance must be 'dark' or 'light', got 'dim'"

  Scenario: A colour that is not #RRGGBB is refused
    Given colour "penumbra" is "#1D1D2"
    When the palette is checked
    Then it is refused with "colour 'penumbra' is not a #RRGGBB hex value: '#1D1D2'"

  Scenario: Missing roles are refused, all named
    Given role "syntax.type" is removed
    And role "syntax.keyword" is removed
    When the palette is checked
    Then it is refused with "missing roles: syntax.keyword, syntax.type"

  Scenario: Unknown roles are refused, all named
    Given a new role "syntax.sparkle" points at "sky"
    And a new role "syntax.glitter" points at "sky"
    When the palette is checked
    Then it is refused with "unknown roles: syntax.glitter, syntax.sparkle"

  Scenario: A role pointing at an unknown colour is refused
    Given role "syntax.keyword" points at "pink"
    When the palette is checked
    Then it is refused with "role 'syntax.keyword' points at unknown colour 'pink'"

  Scenario: Fewer than 16 terminal colours are refused
    Given the last terminal colour is removed
    When the palette is checked
    Then it is refused with "terminal.ansi needs 16 colours, got 15"

  Scenario: A terminal colour pointing at an unknown colour is refused
    Given terminal colour 0 is "void"
    When the palette is checked
    Then it is refused with "terminal.ansi slot 0 points at unknown colour 'void'"

  Scenario: A colour no role or terminal slot uses is refused
    Given a new colour "nova" is "#FFFFFF"
    When the palette is checked
    Then it is refused with "colour 'nova' is not used by any role or ANSI slot"

  Scenario: A style for an unknown role is refused
    Given a new style for role "syntax.sparkle" is "italic"
    When the palette is checked
    Then it is refused with "style for unknown role 'syntax.sparkle'"

  Scenario: An unknown style is refused
    Given role "syntax.keyword" is styled "wavy"
    When the palette is checked
    Then it is refused with "role 'syntax.keyword' has unknown style 'wavy'"
