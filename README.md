[![Python build and test](https://github.com/thaeber/figure-tools/actions/workflows/python-build-and-test.yml/badge.svg)](https://github.com/thaeber/figure-tools/actions/workflows/python-build-and-test.yml)

# figure-tools

A small Python package for setting up a consistent workflow for creating images in scientific publications with matplotlib and with research data management (RDM) in mind.

## Installation

> Currently the library is not in the PyPi package index.

Install the package using `pip`

```shell
pip install git+https://github.com/thaeber/figure-tools.git#egg=figure-tools
```

or `conda`, by utilizing the pip support in the `environment.yml` file:

```yaml
name: <env-name>
channels:
  - defaults
dependencies:
  - python
  - pip
  # list of additional packages
  # ...
  # ...
  - pip:
      - git+https://github.com/thaeber/figure-tools.git#egg=figure-tools
```

## Quickstart

> :exclamation: We assume that all scripts for creating the figures are managed in
> a git repository to help in research data management. That is, the `git`
> executable must be reachable through the `PATH` environment variable.

Creating and saving figures always follows the same workflow:

```python
import numpy as np
import matplotlib.pyplot as plt
from figure_tools import apply_style, create_figure, save_figure

# Apply a common style and figure size. For example, the default
# figure size might be valid for a single column figure in a journal.
apply_style()

# Create a new figure that is one column wide (1x) and has
# the default height.
fig = create_figure(width="1x")

# ... put your own plotting logic here
# ...
# ...
x = np.linspace(0, 10, 100)
plt.plot(x, np.sin(x), "-")
plt.plot(x, np.sin(2.3 * x), "-")
plt.xlabel("$t$ / s")
plt.ylabel("amplitude")
# ...
# ...
# ...

plt.tight_layout()

# Save the current figure in "png" format. The image will have the same
# name as the python script, except for another suffix.
save_figure(__file__)
```

This will create the following figure:

![Quickstart Figure](doc/images/create_quickstart_figure.png)

By default the package will add the git tag and commit hash (as obtained by `git describe --always`) as well as the script name (the `__file__` parameter above) to the figure as annotation (see top-left and top-right corners). This behavior can be configured by environment variables.

The same information is passed to the `metadata` parameter of [`fig.savefig`](https://matplotlib.org/api/_as_gen/matplotlib.pyplot.savefig.html?highlight=savefig#matplotlib.pyplot.savefig), so it can be retrieved later, e.g. with the [pillow](https://github.com/python-pillow/Pillow) package and the [`Image.info`](https://pillow.readthedocs.io/en/stable/handbook/concepts.html#info) field. Additionally, the metadata contains the output of `git blame` for the script file, so that the changes made to the figure can be traced back to the individual commits. The `load_image_metadata` and `print_image_metadata` functions can be used to load or directly output the metadata. Internally the functions use the `Image.info` field of the `pillow` package. The output of `print_image_metadata` for the above image yields:

```yaml
       Software: Matplotlib version3.3.2, https://matplotlib.org/
        created: 2020-10-21 12:32:33.083226+00:00
     git-commit: v0.2.0-1-gca2bc9d-dirty
script-filename: create_quickstart_figure.py
      git-blame: ca2bc9df (thaeber           2020-10-21 14:29:39 +0200  1) #%%
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200  1) #%%
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200  2) import numpy as np
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200  3) import matplotlib.pyplot as plt
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200  4) from figure_tools import apply_style, create_figure, save_figure
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200  5)
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200  6) # %%
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200  7) apply_style()
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200  8)
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200  9) # %%
                 00000000 (Not Committed Yet 2020-10-21 14:32:33 +0200 10) fig = create_figure(width='1x')
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 11)
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 12) # ... put your own plotting logic here
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 13) # ...
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 14) # ...
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 15) x = np.linspace(0, 10, 50)
                 00000000 (Not Committed Yet 2020-10-21 14:32:33 +0200 16) plt.plot(x, np.sin(x), '.-')
                 00000000 (Not Committed Yet 2020-10-21 14:32:33 +0200 17) plt.plot(x, np.sin(2.3 * x), '.-')
                 00000000 (Not Committed Yet 2020-10-21 14:32:33 +0200 18) plt.xlabel('$t$ / s')
                 00000000 (Not Committed Yet 2020-10-21 14:32:33 +0200 19) plt.ylabel('amplitude')
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 20) # ...
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 21) # ...
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 22) # ...
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 23)
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 24) plt.tight_layout()
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 25)
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 26) # Save the current figure in "png" format. The image will have the same
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 27) # name as the python script, except for another suffix.
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 28) save_figure(__file__)
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 29)
                 ca2bc9df (thaeber           2020-10-21 14:29:39 +0200 30) # %%
            dpi: (600, 600)
```

## Styling

> :construction: ... work in progress (see #6). Currently an internal style sheet is used.

Call `apply_style()` to set the matplotlib styling parameters to a common style that also includes a common base figure size for all figures in the project.

## Creating figures

`create_figure()` is a convenience function for creating figures. Internally it is just a wrapper around the [`pyplot.figure()`](https://matplotlib.org/api/_as_gen/matplotlib.pyplot.figure.html?highlight=figure#matplotlib-pyplot-figure) function, but it simplifies the creation of figures with similar size constraints. For example, publications in scientific journals are often printed in two-columns. If the style file defines the with and height of a single-column wide figure then creating a double-column wide figure with the same height is as easy as calling:

```python
fig = create_figure(width="2x")
```

There is no need to remember the physical size of a double-colum wide figure, if the base size is configured appropriately. The width parameter can be any multiple of the base figure width, followed by an 'x', e.g. '1.25x'. The figure height can be specified in the same way using the `height` parameter.

`create_figure` also provides an `aspect_ratio` parameter to create figures with a given width and aspect ratio (height/width). The `aspect_ratio` is ignored if the `height` parameter is present. To create a single-column wide figure with an aspect ratio of 1.0 call:

```python
fig = create_figure(width="1x", aspect_ratio=1.0)
```

The width and height parameters are not constrained to multiples or fractions of the base figure size. It is also possible to specify the absolute size of the images in physical units, which consists of a number followed by one of the supported length units (cm, mm, inch). Examples:

```python
# create figure that is 8cm wide and 60mm high
fig = create_figure(width="8cm", height="60mm")

# create a figure that is 8cm wide with an aspect ratio of 1.0,
# so that the final height will also be 8cm
fig = create_figure(width="8cm", aspect_ratio=1.0)

# create a figure with a size of 3-by-2 inches
fig = create_figure(width="3inch", height="2inch")
```

`float` values passed to the `width` and `height` parameters are passed directly to the `figsize` parameter of the `pyplot.figure()` call, thus representing the size of the figure in inches, the internal length unit of matplotlib.

## Saving figures

Figures are saved using the `save_figure` function:

```python
def save_figure(
    filename: str | Path,
    figure: Figure | None = None,
    formats: Iterable[str] = (".png",),
    index: str | None = None,
    **kws,
): ...
```

The first parameter should be the full path of the python script used to generate the figure. Within a python script it is recommended to use the predefined `__file__` variable, which the imports system populates with the full path and name of the current file. Internally the `save_figure` function replaces the '.py' suffix with the appropriate suffix for the requested image format. Thus, `save_figure` is most commonly called as:

```python
save_figure(__file__)
```

If `__file__` is unavailable, e.g. in a Jupyter notebook, pass a path explicitly. The [image path settings](#image-path) determine where the image is saved.

> :warning: When using a filename other than that of the script that generated the figure and that is under version control, the automatic assignment of git commit hashes and blame metadata can lead to meaningless results.

The second parameter is a reference to the figure that should be saved. If omitted or set to None, the function uses the current figure (see [pyplot.gcf()](https://matplotlib.org/api/_as_gen/matplotlib.pyplot.gcf.html?highlight=gcf#matplotlib-pyplot-gcf)).

`formats` is an iterable of file extensions with or without a leading dot. The default is `(".png",)`. Some Matplotlib backends reject the metadata added by `save_figure`.

Use `index` to distinguish figures from the same script. For example, `save_figure(__file__, index="a")` in `line.py` produces `line.a.png`.

Additional keyword arguments are passed to [`Figure.savefig`](https://matplotlib.org/api/_as_gen/matplotlib.figure.Figure.html?highlight=savefig#matplotlib.figure.Figure.savefig) with defaults of `dpi=600` and `transparent=False`. If you supply a `metadata` dictionary, `save_figure` updates it in place with the creation time, script name and Git information.

### Image path

By default, `save_figure(__file__)` in `plots/line.py` creates `images/plots/line.png` under the Git repository root. Missing directories are created automatically.

- `FIG_TOOLS_WORKSPACE_ROOT` defaults to the Git root detected from the current working directory. Set it to an absolute parent directory of the script to preserve the script's path relative to that directory. Set it to an empty string to disable detection. Without a workspace root, only the script's basename is used.
- `FIG_TOOLS_IMAGE_PATH` defaults to `images/` under the workspace root, or under the current working directory if there is no workspace. Set it to another directory to redirect the output, or to an empty string to save images alongside the script.
