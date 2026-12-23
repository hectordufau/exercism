"""Functions to help play and score a game of blackjack."""

BLACKJACK_VALUE = 21
FACE_CARD_VALUE = 10
FACE_CARDS = frozenset({"J", "Q", "K"})
ACE_CARD = "A"
ACE_LOW_VALUE = 1
ACE_HIGH_VALUE = 11
DOUBLE_DOWN_VALUES = frozenset({9, 10, 11})


def value_of_card(card: str) -> int:
    """Determine the scoring value of a card."""

    if card in FACE_CARDS:
        return FACE_CARD_VALUE

    if card == ACE_CARD:
        return ACE_LOW_VALUE

    return int(card)


def higher_card(
    card_one: str, card_two: str
) -> str | tuple[str, str]:
    """Return the higher card or both cards if their values are equal."""

    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)

    if value_one > value_two:
        return card_one

    if value_two > value_one:
        return card_two

    return card_one, card_two


def value_of_ace(card_one: str, card_two: str) -> int:
    """Determine the most advantageous value for an upcoming ace."""

    if ACE_CARD in {card_one, card_two}:
        return ACE_LOW_VALUE

    total = value_of_card(card_one) + value_of_card(card_two)

    if total + ACE_HIGH_VALUE <= BLACKJACK_VALUE:
        return ACE_HIGH_VALUE

    return ACE_LOW_VALUE


def is_blackjack(card_one: str, card_two: str) -> bool:
    """Determine whether two cards form a natural blackjack."""

    return (
        card_one == ACE_CARD
        and value_of_card(card_two) == FACE_CARD_VALUE
    ) or (
        card_two == ACE_CARD
        and value_of_card(card_one) == FACE_CARD_VALUE
    )


def can_split_pairs(card_one: str, card_two: str) -> bool:
    """Determine whether two cards have equal scoring values."""

    return value_of_card(card_one) == value_of_card(card_two)


def can_double_down(card_one: str, card_two: str) -> bool:
    """Determine whether the hand qualifies for a double-down bet."""

    total = value_of_card(card_one) + value_of_card(card_two)

    return total in DOUBLE_DOWN_VALUES