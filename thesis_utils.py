import matplotlib.pyplot as plt
import matplotlib as mpl
import os

# Latex parameter
_TEXTWIDTH_CM   = 15.5
_HW_RATIO       = 0.72
_FONT_SIZE_MAIN = 12
_FONT_SIZE_SEC  =  8
_LINE_WIDTH     =  1.2

_LATEX_PREAMBLE = r"\usepackage[utf8]{inputenc} \usepackage[T1]{fontenc} \usepackage{amsmath}"

# Plot directory
_PLOTS_DIR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Plots'))

# Activate LaTeX rendering on import so \textrm etc. work before plot_thesis() is called
plt.rcParams.update({
    "text.usetex":         True,
    "font.family":         "serif",
    "font.size":           _FONT_SIZE_MAIN,
    "text.latex.preamble": _LATEX_PREAMBLE,
})


def plot_thesis(fig, figure_name, figure_type='figure', grid=False):
    """formats and saves a python figure

    Usage:
        plot_thesis(fig, 'test', 'figure')
        plot_thesis(fig, 'test', 'tiles')


    Args:
        fig:         matplotlib figure
        figure_name: file name
        figure_type: 'figure' (80 % Textbreite) or 'tiles' (full textwidth)
    """
    print(f'Plots are being configured and saved: {figure_name}...')

    # 2. White background
    fig.patch.set_facecolor('white')

    for ax in fig.get_axes():
        ax.set_facecolor('white')

        # 3. Axis black
        for spine in ax.spines.values():
            spine.set_edgecolor('black')
        ax.tick_params(colors='black', which='both')
        ax.xaxis.label.set_color('black')
        ax.yaxis.label.set_color('black')
        ax.title.set_color('black')
        for txt in ax.texts:
            txt.set_fontsize(_FONT_SIZE_SEC)

        # 4. Box on
        for spine in ax.spines.values():
            spine.set_visible(True)

        # 5. Line width
        #for line in ax.get_lines():
        #    line.set_linewidth(_LINE_WIDTH)

        # 6. Grid
        if grid:
            ax.grid(True, color='black', linestyle='-', linewidth=0.3, alpha=0.15)
        else:
            ax.grid(False)

        # 7. Legend: 8 pt, square black box — rebuild so frame sizes to 8 pt
        legend = ax.get_legend()
        if legend:
            handles = legend.legend_handles
            labels  = [t.get_text() for t in legend.get_texts()]
            loc     = legend._loc
            frameon = legend.get_frame_on()
            legend  = ax.legend(handles=handles, labels=labels, loc=loc,
                                fontsize=_FONT_SIZE_SEC, frameon=frameon,
                                edgecolor='black', facecolor='white',
                                borderpad=0.3, borderaxespad=1.0)
            if frameon:
                legend.get_frame().set_alpha(1.0)
                legend.get_frame().set_boxstyle('square', pad=0.2)

    # 7. Annotation: 8 pt
    for child in fig.get_children():
        if isinstance(child, mpl.text.Annotation):
            child.set_fontsize(_FONT_SIZE_SEC)

    # 8. Figure size
    width_cm  = _TEXTWIDTH_CM * (0.8 if figure_type == 'figure' else 1.0)
    height_cm = width_cm * _HW_RATIO
    fig.set_size_inches(width_cm / 2.54, height_cm / 2.54)
    fig.tight_layout()

    # 9. Save as vector pdf
    os.makedirs(_PLOTS_DIR, exist_ok=True)
    out_path = os.path.join(_PLOTS_DIR, figure_name + '.pdf')
    fig.savefig(out_path, format='pdf')

    print(f'*done -> {out_path}\n')