import matplotlib as mpl
import matplotlib.pyplot as plt
import pytest

from figure_tools import apply_style, create_figure, create_style_file


def test_apply_local_style(tmp_path):
    with mpl.rc_context({'figure.figsize': [9, 8]}):
        path = create_style_file(
            tmp_path / 'paper.mplstyle', width='80mm', height='6cm'
        )
        assert mpl.rcParams['figure.figsize'] == [9, 8]

        apply_style(path)
        fig = create_figure(width='2x')
        try:
            assert fig.get_size_inches() == pytest.approx([160 / 25.4, 6 / 2.54])
        finally:
            plt.close(fig)


def test_relative_size_uses_packaged_defaults(tmp_path):
    with mpl.rc_context({'figure.figsize': [9, 8]}):
        path = create_style_file(str(tmp_path / 'wide.mplstyle'), width='2x')
        style = mpl.rc_params_from_file(path, use_default_template=False)
        assert style['figure.figsize'] == pytest.approx([2 * 3.15, 2.36])


def test_preserve_existing_file(tmp_path):
    path = tmp_path / 'custom.mplstyle'
    path.write_text('font.size: 11\n')
    with pytest.raises(FileExistsError):
        create_style_file(path)
    assert path.read_text() == 'font.size: 11\n'


@pytest.mark.parametrize('size', ['bad', 0, -1, float('nan'), float('inf')])
def test_invalid_size_leaves_no_file(tmp_path, size):
    path = tmp_path / 'invalid.mplstyle'
    with pytest.raises(ValueError):
        create_style_file(path, height=size)
    assert not path.exists()
