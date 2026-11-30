Feature: Consistency
  Every theme variant gives a hex value to each colour the family names, and the family's roles
  point at those colours, so a meaning never changes between variants. A variant may point single
  roles at other colours. A palette that breaks a rule generates nothing.

  Background:
    Given the "penumbra" palette

  Scenario: A light appearance is accepted
    Given the appearance is "light"
    When the palette is checked
    Then it is accepted

  Scenario: An appearance other than dark or light is refused
    Given the appearance is "dim"
    When the palette is checked
    Then it is refused with "appearance must be 'dark' or 'light', got 'dim'"

  Scenario: A variant missing family colours is refused, all named
    Given the variant has no colour "umbra"
    And the variant has no colour "dust"
    When the palette is checked
    Then it is refused with "missing colours: dust, umbra"

  Scenario: Variant colours the family doesn't name are refused, all named
    Given the variant adds colour "nova" as "#FFFFFF"
    And the variant adds colour "comet" as "#EEEEEE"
    When the palette is checked
    Then it is refused with "unknown colours: comet, nova"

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

  Scenario: A variant may point a role at another of its colours
    Given the variant points role "diff.added" at "sky"
    When the palette is checked
    Then it is accepted

  Scenario: A variant pointing an unknown role is refused
    Given the variant points role "syntax.sparkle" at "sky"
    When the palette is checked
    Then it is refused with "unknown roles: syntax.sparkle"

  Scenario: A variant pointing a role at an unknown colour is refused
    Given the variant points role "diff.added" at "pink"
    When the palette is checked
    Then it is refused with "role 'diff.added' points at unknown colour 'pink'"

  Scenario: Fewer than 16 terminal colours are refused
    Given the last dark terminal colour is removed
    When the palette is checked
    Then it is refused with "terminal.dark needs 16 colours, got 15"

  Scenario: A terminal colour pointing at an unknown colour is refused
    Given dark terminal colour 0 is "void"
    When the palette is checked
    Then it is refused with "terminal.dark slot 0 points at unknown colour 'void'"

  Scenario: A colour no role or terminal slot uses is refused
    Given the family adds colour "nova"
    And the variant adds colour "nova" as "#FFFFFF"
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
