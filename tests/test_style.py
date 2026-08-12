import matplotlib.font_manager as fm
import matplotlib.pyplot as plt

import thesistools  # noqa: F401  (import registers the bundled fonts and styles)


def test_thesis_style_is_registered():
    assert "thesis" in plt.style.available
    assert "thesis" in plt.style.library


def test_thesis_style_uses_noto_sans():
    style = plt.style.library["thesis"]
    assert style["font.family"] == ["sans-serif"]
    assert "Noto Sans" in style["font.sans-serif"]


def test_thesis_style_colour_cycle_has_ten_colours():
    style = plt.style.library["thesis"]
    colours = style["axes.prop_cycle"].by_key()["color"]
    assert len(colours) == 10
    assert len(set(colours)) == 10


def test_noto_sans_is_registered_with_font_manager():
    resolved_path = fm.findfont(fm.FontProperties(family="Noto Sans"))
    assert "notosans" in resolved_path.lower().replace(" ", "").replace("-", "")


def test_thesis_style_renders_a_figure(tmp_path):
    with plt.style.context("thesis"):
        fig, ax = plt.subplots()
        try:
            ax.plot([1, 2, 3], [1, 4, 9], label=r"$\alpha^2$")
            ax.set_xlabel("x label")
            ax.legend()
            out_path = tmp_path / "fig.pdf"
            fig.savefig(out_path)
        finally:
            plt.close(fig)
    assert out_path.exists()
    assert out_path.stat().st_size > 0
