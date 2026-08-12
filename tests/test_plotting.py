import matplotlib.pyplot as plt
import pytest

from thesistools.plotting import (
    add_subfig_label,
    get_colour,
    offset,
    panel_labeller,
    presentation_size,
    set_size,
)


def test_panel_labeller_sequence():
    labeller = panel_labeller()
    assert [labeller.next() for _ in range(3)] == ["a", "b", "c"]


def test_panel_labeller_custom_sequence():
    labeller = panel_labeller(sequence="XYZ")
    assert labeller.next() == "X"
    assert labeller.next() == "Y"


def test_set_size_wide_is_shorter_than_wide():
    width, height = set_size("wide")
    assert width > 0
    assert height < width


def test_set_size_tall_is_taller_than_wide():
    width, height = set_size("tall")
    assert height > width


def test_set_size_numeric_aspect_scales_height():
    width, height = set_size(0.5)
    assert height == pytest.approx(width * 0.5)


def test_set_size_unknown_aspect_is_square():
    width, height = set_size("square")
    assert width == height


def test_get_colour_known_key():
    assert get_colour("CPS") == "k"
    assert get_colour("Rec") == "#332288"


def test_get_colour_unknown_key_returns_default():
    assert get_colour("not-a-real-key") == "#555555"


def test_offset_returns_a_transform():
    fig, ax = plt.subplots()
    try:
        transform = offset(fig, ax, n=2, yOff=10)
        assert transform is not None
    finally:
        plt.close(fig)


def test_add_subfig_label_adds_bracketed_annotation():
    fig, ax = plt.subplots()
    try:
        ax.plot([0, 1], [0, 1])
        labeller = panel_labeller()
        add_subfig_label(ax, labeller.next())
        assert len(ax.texts) == 1
        assert ax.texts[0].get_text() == "(a)"
    finally:
        plt.close(fig)


def test_add_subfig_label_without_brackets():
    fig, ax = plt.subplots()
    try:
        ax.plot([0, 1], [0, 1])
        add_subfig_label(ax, "b", brackets=False)
        assert ax.texts[0].get_text() == "b"
    finally:
        plt.close(fig)


def test_presentation_size_sets_expected_rcparams():
    with plt.rc_context():
        presentation_size("A4")
        assert plt.rcParams["font.size"] == 32
        assert plt.rcParams["figure.dpi"] == 200
        assert plt.rcParams["lines.linewidth"] == 2


def test_presentation_size_unknown_size_raises():
    with plt.rc_context():
        with pytest.raises(KeyError):
            presentation_size("A99")
