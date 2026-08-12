from thesistools.styles_discovery import (
    read_style_directory,
    read_styles_in_folders,
    update_nested_dict,
)


def test_read_style_directory_finds_mplstyle_files(tmp_path):
    (tmp_path / "sample.mplstyle").write_text("lines.linewidth : 2\n")
    (tmp_path / "not_a_style.txt").write_text("ignored\n")

    styles = read_style_directory(tmp_path)

    assert list(styles) == ["sample"]
    assert styles["sample"]["lines.linewidth"] == 2.0


def test_read_style_directory_empty_folder(tmp_path):
    assert read_style_directory(tmp_path) == {}


def test_read_styles_in_folders_is_recursive(tmp_path):
    (tmp_path / "top.mplstyle").write_text("lines.linewidth : 1\n")
    nested = tmp_path / "nested"
    nested.mkdir()
    (nested / "sub.mplstyle").write_text("lines.linewidth : 3\n")

    styles = read_styles_in_folders(tmp_path)

    assert set(styles) == {"top", "sub"}


def test_update_nested_dict_merges_one_level_deep():
    main = {"a": {"x": 1, "y": 2}}
    update_nested_dict(main, {"a": {"y": 20, "z": 30}})
    assert main == {"a": {"x": 1, "y": 20, "z": 30}}


def test_update_nested_dict_adds_new_keys():
    main = {}
    result = update_nested_dict(main, {"b": {"x": 1}})
    assert result is main
    assert main == {"b": {"x": 1}}
