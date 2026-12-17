"""Tests for all Qlementine widget classes."""

from __future__ import annotations

import gc
import weakref
from typing import TYPE_CHECKING

import pytest
from _qt_compat import (
    QAction,
    QApplication,
    QColor,
    QIcon,
    Qlementine,
    QMargins,
    QPoint,
    QPointF,
    QSize,
    Qt,
    QtCore,
    QtGui,
    QTimer,
    QtWidgets,
    QWidget,
)

if TYPE_CHECKING:
    from pytestqt.qtbot import QtBot

# ============================================================
# Switch
# ============================================================


def test_switch_create(qapp: QApplication) -> None:
    assert Qlementine.Switch() is not None


def test_switch_default_not_tristate(qapp: QApplication) -> None:
    assert Qlementine.Switch().isTristate() is False


def test_switch_set_tristate(qapp: QApplication) -> None:
    sw = Qlementine.Switch()
    sw.setTristate(True)
    assert sw.isTristate() is True


def test_switch_tristate_signal(qtbot: QtBot) -> None:
    sw = Qlementine.Switch()
    with qtbot.waitSignal(sw.tristateChanged):
        sw.setTristate(True)


def test_switch_default_check_state(qapp: QApplication) -> None:
    assert Qlementine.Switch().checkState() == Qt.CheckState.Unchecked


def test_switch_set_check_state_checked(qapp: QApplication) -> None:
    sw = Qlementine.Switch()
    sw.setCheckState(Qt.CheckState.Checked)
    assert sw.checkState() == Qt.CheckState.Checked


def test_switch_set_check_state_indeterminate(qapp: QApplication) -> None:
    sw = Qlementine.Switch()
    sw.setTristate(True)
    sw.setCheckState(Qt.CheckState.PartiallyChecked)
    assert sw.checkState() == Qt.CheckState.PartiallyChecked


def test_switch_check_state_changed_signal(qtbot: QtBot) -> None:
    sw = Qlementine.Switch()
    with qtbot.waitSignal(sw.checkStateChanged):
        sw.setCheckState(Qt.CheckState.Checked)


def test_switch_default_no_accessibility_symbols(qapp: QApplication) -> None:
    assert Qlementine.Switch().showAccessibilitySymbols() is False


def test_switch_set_accessibility_symbols(qapp: QApplication) -> None:
    sw = Qlementine.Switch()
    sw.setShowAccessibilitySymbols(True)
    assert sw.showAccessibilitySymbols() is True


def test_switch_accessibility_symbols_signal(qtbot: QtBot) -> None:
    sw = Qlementine.Switch()
    with qtbot.waitSignal(sw.showAccessibilitySymbolsChanged):
        sw.setShowAccessibilitySymbols(True)


def test_switch_size_hint(qapp: QApplication) -> None:
    sh = Qlementine.Switch().sizeHint()
    assert sh.width() > 0
    assert sh.height() > 0


# ============================================================
# Label
# ============================================================


def test_label_create_empty(qapp: QApplication) -> None:
    assert Qlementine.Label() is not None


def test_label_create_with_text(qapp: QApplication) -> None:
    assert Qlementine.Label("Hello").text() == "Hello"


def test_label_create_with_text_and_role(qapp: QApplication) -> None:
    label = Qlementine.Label("Title", Qlementine.TextRole.H1)
    assert label.text() == "Title"
    assert label.role() == Qlementine.TextRole.H1


def test_label_default_role(qapp: QApplication) -> None:
    assert Qlementine.Label().role() == Qlementine.TextRole.Default


def test_label_set_role(qapp: QApplication) -> None:
    label = Qlementine.Label()
    label.setRole(Qlementine.TextRole.H3)
    assert label.role() == Qlementine.TextRole.H3


def test_label_all_text_roles(qapp: QApplication) -> None:
    for role in (
        Qlementine.TextRole.Caption,
        Qlementine.TextRole.Default,
        Qlementine.TextRole.H1,
        Qlementine.TextRole.H2,
        Qlementine.TextRole.H3,
        Qlementine.TextRole.H4,
        Qlementine.TextRole.H5,
    ):
        label = Qlementine.Label()
        label.setRole(role)
        assert label.role() == role


def test_label_role_changed_signal(qtbot: QtBot) -> None:
    label = Qlementine.Label()
    with qtbot.waitSignal(label.roleChanged):
        label.setRole(Qlementine.TextRole.H1)


# ============================================================
# LineEdit
# ============================================================


def test_line_edit_create(qapp: QApplication) -> None:
    assert Qlementine.LineEdit() is not None


def test_line_edit_default_status(qapp: QApplication) -> None:
    assert Qlementine.LineEdit().status() == Qlementine.Status.Default


def test_line_edit_set_status(qapp: QApplication) -> None:
    le = Qlementine.LineEdit()
    le.setStatus(Qlementine.Status.Error)
    assert le.status() == Qlementine.Status.Error


def test_line_edit_all_statuses(qapp: QApplication) -> None:
    le = Qlementine.LineEdit()
    for status in (
        Qlementine.Status.Default,
        Qlementine.Status.Info,
        Qlementine.Status.Success,
        Qlementine.Status.Warning,
        Qlementine.Status.Error,
    ):
        le.setStatus(status)
        assert le.status() == status


def test_line_edit_default_no_monospace(qapp: QApplication) -> None:
    assert Qlementine.LineEdit().useMonoSpaceFont() is False


def test_line_edit_set_monospace(qapp: QApplication) -> None:
    le = Qlementine.LineEdit()
    le.setUseMonoSpaceFont(True)
    assert le.useMonoSpaceFont() is True


def test_line_edit_status_changed_signal(qtbot: QtBot) -> None:
    le = Qlementine.LineEdit()
    with qtbot.waitSignal(le.statusChanged):
        le.setStatus(Qlementine.Status.Error)


def test_line_edit_icon_changed_signal(qtbot: QtBot) -> None:
    le = Qlementine.LineEdit()
    with qtbot.waitSignal(le.iconChanged):
        le.setIcon(QIcon())


# ============================================================
# PlainTextEdit
# ============================================================


def test_plain_text_edit_create(qapp: QApplication) -> None:
    assert Qlementine.PlainTextEdit() is not None


def test_plain_text_edit_default_status(qapp: QApplication) -> None:
    assert Qlementine.PlainTextEdit().status() == Qlementine.Status.Default


def test_plain_text_edit_set_status(qapp: QApplication) -> None:
    pte = Qlementine.PlainTextEdit()
    pte.setStatus(Qlementine.Status.Success)
    assert pte.status() == Qlementine.Status.Success


def test_plain_text_edit_default_no_monospace(qapp: QApplication) -> None:
    assert Qlementine.PlainTextEdit().useMonoSpaceFont() is False


def test_plain_text_edit_set_monospace(qapp: QApplication) -> None:
    pte = Qlementine.PlainTextEdit()
    pte.setUseMonoSpaceFont(True)
    assert pte.useMonoSpaceFont() is True


def test_plain_text_edit_size_hints(qapp: QApplication) -> None:
    pte = Qlementine.PlainTextEdit()
    assert pte.sizeHint().width() > 0
    assert pte.minimumSizeHint().width() > 0


def test_plain_text_edit_status_changed_signal(qtbot: QtBot) -> None:
    pte = Qlementine.PlainTextEdit()
    with qtbot.waitSignal(pte.statusChanged):
        pte.setStatus(Qlementine.Status.Warning)


# ============================================================
# ColorButton
# ============================================================


def test_color_button_create(qapp: QApplication) -> None:
    assert Qlementine.ColorButton() is not None


def test_color_button_create_with_color(qapp: QApplication) -> None:
    cb = Qlementine.ColorButton(QColor(255, 0, 0))
    assert cb.color() == QColor(255, 0, 0)


def test_color_button_create_with_color_and_mode(qapp: QApplication) -> None:
    cb = Qlementine.ColorButton(QColor(0, 255, 0), Qlementine.ColorMode.RGB)
    assert cb.color() == QColor(0, 255, 0)
    assert cb.colorMode() == Qlementine.ColorMode.RGB


def test_color_button_default_color_mode_rgba(qapp: QApplication) -> None:
    assert Qlementine.ColorButton().colorMode() == Qlementine.ColorMode.RGBA


def test_color_button_set_color(qapp: QApplication) -> None:
    cb = Qlementine.ColorButton()
    cb.setColor(QColor(0, 0, 255))
    assert cb.color() == QColor(0, 0, 255)


def test_color_button_color_changed_signal(qtbot: QtBot) -> None:
    cb = Qlementine.ColorButton()
    with qtbot.waitSignal(cb.colorChanged):
        cb.setColor(QColor(100, 100, 100))


def test_color_button_set_color_mode(qapp: QApplication) -> None:
    cb = Qlementine.ColorButton()
    cb.setColorMode(Qlementine.ColorMode.RGB)
    assert cb.colorMode() == Qlementine.ColorMode.RGB


def test_color_button_color_mode_changed_signal(qtbot: QtBot) -> None:
    cb = Qlementine.ColorButton()
    with qtbot.waitSignal(cb.colorModeChanged):
        cb.setColorMode(Qlementine.ColorMode.RGB)


def test_color_button_size_hint(qapp: QApplication) -> None:
    sh = Qlementine.ColorButton().sizeHint()
    assert sh.width() > 0
    assert sh.height() > 0


# ============================================================
# ColorEditor
# ============================================================


def test_color_editor_create(qapp: QApplication) -> None:
    assert Qlementine.ColorEditor() is not None


def test_color_editor_create_with_color(qapp: QApplication) -> None:
    ce = Qlementine.ColorEditor(QColor(255, 128, 0))
    assert ce.color() == QColor(255, 128, 0)


def test_color_editor_set_color(qapp: QApplication) -> None:
    ce = Qlementine.ColorEditor()
    ce.setColor(QColor(10, 20, 30))
    assert ce.color() == QColor(10, 20, 30)


def test_color_editor_color_changed_signal(qtbot: QtBot) -> None:
    ce = Qlementine.ColorEditor()
    with qtbot.waitSignal(ce.colorChanged):
        ce.setColor(QColor(50, 50, 50))


def test_color_editor_set_color_mode(qapp: QApplication) -> None:
    ce = Qlementine.ColorEditor()
    ce.setColorMode(Qlementine.ColorMode.RGB)
    assert ce.colorMode() == Qlementine.ColorMode.RGB


def test_color_editor_color_mode_changed_signal(qtbot: QtBot) -> None:
    ce = Qlementine.ColorEditor()
    with qtbot.waitSignal(ce.colorModeChanged):
        ce.setColorMode(Qlementine.ColorMode.RGB)


# ============================================================
# IconWidget
# ============================================================


def test_icon_widget_create(qapp: QApplication) -> None:
    assert Qlementine.IconWidget() is not None


def test_icon_widget_size_hint(qapp: QApplication) -> None:
    sh = Qlementine.IconWidget().sizeHint()
    assert sh.width() >= 0
    assert sh.height() >= 0


def test_icon_widget_set_icon_size(qapp: QApplication) -> None:
    iw = Qlementine.IconWidget()
    iw.setIconSize(QSize(32, 32))
    assert iw.iconSize() == QSize(32, 32)


def test_icon_widget_icon_changed_signal(qtbot: QtBot) -> None:
    iw = Qlementine.IconWidget()
    with qtbot.waitSignal(iw.iconChanged):
        iw.setIcon(QIcon())


def test_icon_widget_icon_size_changed_signal(qtbot: QtBot) -> None:
    iw = Qlementine.IconWidget()
    with qtbot.waitSignal(iw.iconSizeChanged):
        iw.setIconSize(QSize(48, 48))


# ============================================================
# LoadingSpinner
# ============================================================


def test_loading_spinner_create(qapp: QApplication) -> None:
    assert Qlementine.LoadingSpinner() is not None


def test_loading_spinner_default_not_spinning(qapp: QApplication) -> None:
    assert Qlementine.LoadingSpinner().spinning() is False


def test_loading_spinner_set_spinning(qapp: QApplication) -> None:
    sp = Qlementine.LoadingSpinner()
    sp.setSpinning(True)
    assert sp.spinning() is True


def test_loading_spinner_size_hints(qapp: QApplication) -> None:
    sp = Qlementine.LoadingSpinner()
    assert sp.sizeHint().width() > 0
    assert sp.minimumSizeHint().width() > 0


def test_loading_spinner_spinning_changed_signal(qtbot: QtBot) -> None:
    sp = Qlementine.LoadingSpinner()
    with qtbot.waitSignal(sp.spinningChanged):
        sp.setSpinning(True)


# ============================================================
# NotificationBadge
# ============================================================


def test_notification_badge_create(qapp: QApplication) -> None:
    assert Qlementine.NotificationBadge() is not None


def test_notification_badge_default_text_empty(qapp: QApplication) -> None:
    assert Qlementine.NotificationBadge().text() == ""


def test_notification_badge_set_text(qapp: QApplication) -> None:
    nb = Qlementine.NotificationBadge()
    nb.setText("5")
    assert nb.text() == "5"


def test_notification_badge_set_background_color(qapp: QApplication) -> None:
    nb = Qlementine.NotificationBadge()
    assert nb.backgroundColor() != QColor(0, 0, 255)
    nb.setBackgroundColor(QColor(0, 0, 255))
    assert nb.backgroundColor() == QColor(0, 0, 255)


def test_notification_badge_set_foreground_color(qapp: QApplication) -> None:
    nb = Qlementine.NotificationBadge()
    assert nb.foregroundColor() != QColor(0, 0, 0)
    nb.setForegroundColor(QColor(0, 0, 0))
    assert nb.foregroundColor() == QColor(0, 0, 0)


def test_notification_badge_set_relative_position(qapp: QApplication) -> None:
    nb = Qlementine.NotificationBadge()
    nb.setRelativePosition(QPoint(10, -10))
    assert nb.relativePosition() == QPoint(10, -10)


def test_notification_badge_set_padding(qapp: QApplication) -> None:
    nb = Qlementine.NotificationBadge()
    m = QMargins(8, 4, 8, 4)
    nb.setPadding(m)
    assert nb.padding() == m


def test_notification_badge_size_hints(qapp: QApplication) -> None:
    nb = Qlementine.NotificationBadge()
    nb.setText("99+")
    assert nb.sizeHint().width() > 0
    assert nb.minimumSizeHint().width() > 0


def test_notification_badge_text_changed_signal(qtbot: QtBot) -> None:
    nb = Qlementine.NotificationBadge()
    with qtbot.waitSignal(nb.textChanged):
        nb.setText("1")


def test_notification_badge_foreground_color_changed_signal(qtbot: QtBot) -> None:
    nb = Qlementine.NotificationBadge()
    with qtbot.waitSignal(nb.foregroundColorChanged):
        nb.setForegroundColor(QColor(255, 0, 0))


def test_notification_badge_background_color_changed_signal(qtbot: QtBot) -> None:
    nb = Qlementine.NotificationBadge()
    with qtbot.waitSignal(nb.backgroundColorChanged):
        nb.setBackgroundColor(QColor(0, 255, 0))


def test_notification_badge_relative_position_changed_signal(qtbot: QtBot) -> None:
    nb = Qlementine.NotificationBadge()
    with qtbot.waitSignal(nb.relativePositionChanged):
        nb.setRelativePosition(QPoint(5, -5))


def test_notification_badge_padding_changed_signal(qtbot: QtBot) -> None:
    nb = Qlementine.NotificationBadge()
    # Default is QMargins(4, 2, 4, 2) — must use a different value.
    with qtbot.waitSignal(nb.paddingChanged):
        nb.setPadding(QMargins(8, 4, 8, 4))


# ============================================================
# Expander
# ============================================================


def test_expander_create(qapp: QApplication) -> None:
    assert Qlementine.Expander() is not None


def test_expander_default_not_expanded(qapp: QApplication) -> None:
    assert Qlementine.Expander().expanded() is False


def test_expander_set_expanded(qapp: QApplication) -> None:
    e = Qlementine.Expander()
    e.setExpanded(True)
    assert e.expanded() is True


def test_expander_toggle_expanded(qapp: QApplication) -> None:
    e = Qlementine.Expander()
    e.toggleExpanded()
    assert e.expanded() is True


def test_expander_default_orientation_vertical(qapp: QApplication) -> None:
    assert Qlementine.Expander().orientation() == Qt.Orientation.Vertical


def test_expander_set_orientation(qapp: QApplication) -> None:
    e = Qlementine.Expander()
    e.setOrientation(Qt.Orientation.Horizontal)
    assert e.orientation() == Qt.Orientation.Horizontal


def test_expander_default_no_content(qapp: QApplication) -> None:
    assert Qlementine.Expander().content() is None


def test_expander_set_content(qapp: QApplication) -> None:
    e = Qlementine.Expander()
    content = QWidget()
    e.setContent(content)
    assert e.content() is content


def test_expander_expanded_changed_signal(qtbot: QtBot) -> None:
    e = Qlementine.Expander()
    with qtbot.waitSignal(e.expandedChanged):
        e.setExpanded(True)


def test_expander_orientation_changed_signal(qtbot: QtBot) -> None:
    e = Qlementine.Expander()
    with qtbot.waitSignal(e.orientationChanged):
        e.setOrientation(Qt.Orientation.Horizontal)


def test_expander_content_changed_signal(qtbot: QtBot) -> None:
    e = Qlementine.Expander()
    with qtbot.waitSignal(e.contentChanged):
        e.setContent(QWidget())


# ============================================================
# Popover
# ============================================================


def test_popover_create(qapp: QApplication) -> None:
    assert Qlementine.Popover() is not None


def test_popover_default_closed(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    assert p.isOpened() is False
    assert p.isClosed() is True


def test_popover_default_position(qapp: QApplication) -> None:
    assert Qlementine.Popover().preferredPosition() == Qlementine.Popover.Position.Left


def test_popover_set_preferred_position(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setPreferredPosition(Qlementine.Popover.Position.Bottom)
    assert p.preferredPosition() == Qlementine.Popover.Position.Bottom


def test_popover_preferred_position_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.preferredPositionChanged):
        p.setPreferredPosition(Qlementine.Popover.Position.Top)


def test_popover_default_alignment(qapp: QApplication) -> None:
    assert (
        Qlementine.Popover().preferredAlignment() == Qlementine.Popover.Alignment.Begin
    )


def test_popover_set_preferred_alignment(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setPreferredAlignment(Qlementine.Popover.Alignment.Center)
    assert p.preferredAlignment() == Qlementine.Popover.Alignment.Center


def test_popover_preferred_alignment_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.preferredAlignmentChanged):
        p.setPreferredAlignment(Qlementine.Popover.Alignment.End)


def test_popover_default_can_be_over_anchor(qapp: QApplication) -> None:
    assert Qlementine.Popover().canBeOverAnchor() is True


def test_popover_set_can_be_over_anchor(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setCanBeOverAnchor(False)
    assert p.canBeOverAnchor() is False


def test_popover_can_be_over_anchor_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.canBeOverAnchorChanged):
        p.setCanBeOverAnchor(False)


def test_popover_default_manual_positioning(qapp: QApplication) -> None:
    assert Qlementine.Popover().manualPositioning() is False


def test_popover_set_manual_positioning(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setManualPositioning(True)
    assert p.manualPositioning() is True


def test_popover_manual_positioning_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.manualPositioningChanged):
        p.setManualPositioning(True)


def test_popover_default_radius(qapp: QApplication) -> None:
    assert Qlementine.Popover().radius() == 8.0


def test_popover_set_radius(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setRadius(16.0)
    assert p.radius() == 16.0


def test_popover_radius_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.radiusChanged):
        p.setRadius(16.0)


def test_popover_default_border_width(qapp: QApplication) -> None:
    assert Qlementine.Popover().borderWidth() == 1.0


def test_popover_set_border_width(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setBorderWidth(2.0)
    assert p.borderWidth() == 2.0


def test_popover_border_width_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.borderWidthChanged):
        p.setBorderWidth(2.0)


def test_popover_default_drop_shadow_radius(qapp: QApplication) -> None:
    assert Qlementine.Popover().dropShadowRadius() == 12.0


def test_popover_set_drop_shadow_radius(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setDropShadowRadius(24.0)
    assert p.dropShadowRadius() == 24.0


def test_popover_drop_shadow_radius_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.dropShadowRadiusChanged):
        p.setDropShadowRadius(24.0)


def test_popover_set_content_widget(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    content = QWidget()
    p.setContentWidget(content)
    assert p.contentWidget() is content


def test_popover_content_widget_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.contentWidgetChanged):
        p.setContentWidget(QWidget())


def test_popover_set_anchor_widget(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    anchor = QWidget()
    p.setAnchorWidget(anchor)
    assert p.anchorWidget() is anchor


def test_popover_anchor_widget_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.anchorWidgetChanged):
        p.setAnchorWidget(QWidget())


def test_popover_set_background_color(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setBackgroundColor(QColor(255, 0, 0))
    assert p.backgroundColor() == QColor(255, 0, 0)


def test_popover_background_color_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.backgroundColorChanged):
        p.setBackgroundColor(QColor(255, 0, 0))


def test_popover_set_border_color(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setBorderColor(QColor(0, 255, 0))
    assert p.borderColor() == QColor(0, 255, 0)


def test_popover_border_color_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.borderColorChanged):
        p.setBorderColor(QColor(0, 255, 0))


def test_popover_set_vertical_spacing(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setVerticalSpacing(20)
    assert p.verticalSpacing() == 20


def test_popover_vertical_spacing_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.verticalSpacingChanged):
        p.setVerticalSpacing(20)


def test_popover_set_horizontal_spacing(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setHorizontalSpacing(15)
    assert p.horizontalSpacing() == 15


def test_popover_horizontal_spacing_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.horizontalSpacingChanged):
        p.setHorizontalSpacing(15)


def test_popover_position_enum_values():
    pos = Qlementine.Popover.Position
    assert pos.Left is not None
    assert pos.Top is not None
    assert pos.Right is not None
    assert pos.Bottom is not None


def test_popover_alignment_enum_values():
    align = Qlementine.Popover.Alignment
    assert align.Begin is not None
    assert align.Center is not None
    assert align.End is not None


def test_popover_set_content_mask_enabled(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setContentMaskEnabled(True)
    assert p.contentMaskEnabled() is True


def test_popover_content_mask_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.contentMaskEnabledChanged):
        p.setContentMaskEnabled(True)


def test_popover_set_delete_content_after_closing(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setDeleteContentAfterClosing(True)
    assert p.deleteContentAfterClosing() is True


def test_popover_delete_content_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.deleteContentAfterClosingChanged):
        p.setDeleteContentAfterClosing(True)


def test_popover_set_drop_shadow_color(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    p.setDropShadowColor(QColor(0, 0, 0, 128))
    assert p.dropShadowColor() == QColor(0, 0, 0, 128)


def test_popover_drop_shadow_color_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.dropShadowColorChanged):
        p.setDropShadowColor(QColor(0, 0, 0, 128))


def test_popover_set_padding(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    m = QMargins(10, 10, 10, 10)
    p.setPadding(m)
    assert p.padding() == m


def test_popover_padding_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.paddingChanged):
        p.setPadding(QMargins(10, 10, 10, 10))


def test_popover_set_screen_padding(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    m = QMargins(20, 20, 20, 20)
    p.setScreenPadding(m)
    assert p.screenPadding() == m


def test_popover_screen_padding_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    # Default is QMargins(10, 10, 10, 10).
    with qtbot.waitSignal(p.screenPaddingChanged):
        p.setScreenPadding(QMargins(30, 30, 30, 30))


def test_popover_drop_shadow_offset_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.dropShadowOffsetChanged):
        p.setDropShadowOffset(QPointF(2.0, 8.0))


def test_popover_opened_changed_signal(qtbot: QtBot) -> None:
    p = Qlementine.Popover()
    with qtbot.waitSignal(p.openedChanged):
        p.setOpened(True)


def test_popover_all_positions(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    for pos in (
        Qlementine.Popover.Position.Left,
        Qlementine.Popover.Position.Top,
        Qlementine.Popover.Position.Right,
        Qlementine.Popover.Position.Bottom,
    ):
        p.setPreferredPosition(pos)
        assert p.preferredPosition() == pos


def test_popover_all_alignments(qapp: QApplication) -> None:
    p = Qlementine.Popover()
    for align in (
        Qlementine.Popover.Alignment.Begin,
        Qlementine.Popover.Alignment.Center,
        Qlementine.Popover.Alignment.End,
    ):
        p.setPreferredAlignment(align)
        assert p.preferredAlignment() == align


# ============================================================
# PopoverButton
# ============================================================


def test_popover_button_create(qapp: QApplication) -> None:
    assert Qlementine.PopoverButton() is not None


def test_popover_button_create_with_text(qapp: QApplication) -> None:
    assert Qlementine.PopoverButton("Click me").text() == "Click me"


def test_popover_button_popover_exists(qapp: QApplication) -> None:
    assert Qlementine.PopoverButton().popover() is not None


def test_popover_button_set_content(qapp: QApplication) -> None:
    pb = Qlementine.PopoverButton()
    content = QWidget()
    pb.setPopoverContentWidget(content)
    assert pb.popoverContentWidget() is content


def test_popover_button_content_signal(qtbot: QtBot) -> None:
    pb = Qlementine.PopoverButton()
    with qtbot.waitSignal(pb.popoverContentWidgetChanged):
        pb.setPopoverContentWidget(QWidget())


def test_popover_button_opened_changed_signal(qtbot: QtBot) -> None:
    pb = Qlementine.PopoverButton()
    pb.setPopoverContentWidget(QWidget())
    with qtbot.waitSignal(pb.popoverOpenedChanged):
        pb.popover().setOpened(True)


# ============================================================
# StatusBadgeWidget
# ============================================================


def test_status_badge_widget_create(qapp: QApplication) -> None:
    assert Qlementine.StatusBadgeWidget() is not None


def test_status_badge_widget_create_with_badge(qapp: QApplication) -> None:
    sb = Qlementine.StatusBadgeWidget(Qlementine.StatusBadge.Error)
    assert sb.badge() == Qlementine.StatusBadge.Error


def test_status_badge_widget_create_with_badge_and_size(qapp: QApplication) -> None:
    sb = Qlementine.StatusBadgeWidget(
        Qlementine.StatusBadge.Warning, Qlementine.StatusBadgeSize.Small
    )
    assert sb.badge() == Qlementine.StatusBadge.Warning
    assert sb.badgeSize() == Qlementine.StatusBadgeSize.Small


def test_status_badge_widget_set_badge(qapp: QApplication) -> None:
    sb = Qlementine.StatusBadgeWidget()
    sb.setBadge(Qlementine.StatusBadge.Info)
    assert sb.badge() == Qlementine.StatusBadge.Info


def test_status_badge_widget_set_badge_size(qapp: QApplication) -> None:
    sb = Qlementine.StatusBadgeWidget()
    sb.setBadgeSize(Qlementine.StatusBadgeSize.Small)
    assert sb.badgeSize() == Qlementine.StatusBadgeSize.Small


def test_status_badge_widget_all_badge_types(qapp: QApplication) -> None:
    for badge in (
        Qlementine.StatusBadge.Success,
        Qlementine.StatusBadge.Info,
        Qlementine.StatusBadge.Warning,
        Qlementine.StatusBadge.Error,
    ):
        sb = Qlementine.StatusBadgeWidget(badge)
        assert sb.badge() == badge


def test_status_badge_widget_size_hint(qapp: QApplication) -> None:
    sh = Qlementine.StatusBadgeWidget().sizeHint()
    assert sh.width() > 0
    assert sh.height() > 0


def test_status_badge_widget_badge_changed_signal(qtbot: QtBot) -> None:
    sb = Qlementine.StatusBadgeWidget()
    with qtbot.waitSignal(sb.badgeChanged):
        sb.setBadge(Qlementine.StatusBadge.Error)


def test_status_badge_widget_badge_size_changed_signal(qtbot: QtBot) -> None:
    sb = Qlementine.StatusBadgeWidget()
    with qtbot.waitSignal(sb.badgeSizeChanged):
        sb.setBadgeSize(Qlementine.StatusBadgeSize.Small)


# ============================================================
# RoundedFocusFrame
# ============================================================


def test_rounded_focus_frame_create(qapp: QApplication) -> None:
    assert Qlementine.RoundedFocusFrame() is not None


def test_rounded_focus_frame_set_radiuses(qapp: QApplication) -> None:
    rff = Qlementine.RoundedFocusFrame()
    r = Qlementine.RadiusesF(8.0)
    rff.setRadiuses(r)
    assert rff.radiuses() == r


def test_rounded_focus_frame_radiuses_changed_signal(qtbot: QtBot) -> None:
    rff = Qlementine.RoundedFocusFrame()
    with qtbot.waitSignal(rff.radiusesChanged):
        rff.setRadiuses(Qlementine.RadiusesF(12.0))


# ============================================================
# CommandLinkButton
# ============================================================


def test_command_link_button_create(qapp: QApplication) -> None:
    assert Qlementine.CommandLinkButton() is not None


def test_command_link_button_create_with_text(qapp: QApplication) -> None:
    btn = Qlementine.CommandLinkButton("Go Forward")
    assert btn.text() == "Go Forward"


def test_command_link_button_create_with_text_and_description(
    qapp: QApplication,
) -> None:
    btn = Qlementine.CommandLinkButton("Title", "Description text here")
    assert btn.text() == "Title"
    assert btn.description() == "Description text here"


def test_command_link_button_height_for_width(qapp: QApplication) -> None:
    btn = Qlementine.CommandLinkButton("Title", "Some description")
    assert btn.heightForWidth(200) > 0


def test_command_link_button_size_hint(qapp: QApplication) -> None:
    sh = Qlementine.CommandLinkButton("Title", "Desc").sizeHint()
    assert sh.width() > 0
    assert sh.height() > 0


# ============================================================
# ActionButton
# ============================================================


def test_action_button_create(qapp: QApplication) -> None:
    assert Qlementine.ActionButton() is not None


def test_action_button_set_action(qapp: QApplication) -> None:
    ab = Qlementine.ActionButton()
    action = QAction("Test Action")
    ab.setAction(action)
    ab.updateFromAction()
    assert ab.text() == "Test Action"


# ============================================================
# AboutDialog
# ============================================================


def test_about_dialog_create(qapp: QApplication) -> None:
    assert Qlementine.AboutDialog() is not None


def test_about_dialog_setters_dont_crash(qapp: QApplication) -> None:
    """Verify all setters run without error."""
    dlg = Qlementine.AboutDialog()
    dlg.setApplicationName("TestApp")
    dlg.setApplicationVersion("1.0.0")
    dlg.setDescription("A test application")
    dlg.setWebsiteUrl("https://example.com")
    dlg.setLicense("MIT")
    dlg.setCopyright("Copyright 2024")
    dlg.addSocialMediaLink("GitHub", "https://github.com")


# ============================================================
# Menu
# ============================================================


def test_menu_create(qapp: QApplication) -> None:
    assert Qlementine.Menu() is not None


def test_menu_update_methods_dont_crash(qapp: QApplication) -> None:
    menu = Qlementine.Menu()
    menu.updateEnabled()
    menu.updateVisible()
    menu.updateProps()


# ============================================================
# SegmentedControl
# ============================================================


def test_segmented_control_create(qapp: QApplication) -> None:
    assert Qlementine.SegmentedControl() is not None


def test_segmented_control_add_items(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    assert sc.addItem("Tab 1") == 0
    assert sc.addItem("Tab 2") == 1
    assert sc.addItem("Tab 3") == 2
    assert sc.itemCount() == 3


def test_segmented_control_default_current_index(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A")
    sc.addItem("B")
    assert sc.currentIndex() == 0


def test_segmented_control_set_current_index(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A")
    sc.addItem("B")
    sc.setCurrentIndex(1)
    assert sc.currentIndex() == 1


def test_segmented_control_get_item_text(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("Hello")
    assert sc.getItemText(0) == "Hello"


def test_segmented_control_set_item_text(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("Old")
    sc.setItemText(0, "New")
    assert sc.getItemText(0) == "New"


def test_segmented_control_remove_item(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A")
    sc.addItem("B")
    sc.addItem("C")
    assert sc.itemCount() == 3
    sc.removeItem(1)
    assert sc.itemCount() == 2
    assert sc.getItemText(0) == "A"
    assert sc.getItemText(1) == "C"


def test_segmented_control_item_enabled(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A")
    assert sc.isItemEnabled(0) is True
    sc.setItemEnabled(0, False)
    assert sc.isItemEnabled(0) is False


def test_segmented_control_items_should_expand(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    assert sc.itemsShouldExpand() is False
    sc.setItemsShouldExpand(True)
    assert sc.itemsShouldExpand() is True


def test_segmented_control_icon_size(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.setIconSize(QSize(24, 24))
    assert sc.iconSize() == QSize(24, 24)


def test_segmented_control_move_to_next(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A")
    sc.addItem("B")
    sc.addItem("C")
    sc.setCurrentIndex(0)
    sc.moveToNextItem()
    assert sc.currentIndex() == 1
    sc.moveToNextItem()
    assert sc.currentIndex() == 2


def test_segmented_control_move_to_previous(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A")
    sc.addItem("B")
    sc.addItem("C")
    sc.setCurrentIndex(2)
    sc.moveToPreviousItem()
    assert sc.currentIndex() == 1
    sc.moveToPreviousItem()
    assert sc.currentIndex() == 0


def test_segmented_control_set_current_data(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A", itemData="data_a")
    sc.addItem("B", itemData="data_b")
    sc.setCurrentData("data_b")
    assert sc.currentIndex() == 1


def test_segmented_control_find_item_index(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A", itemData="alpha")
    sc.addItem("B", itemData="beta")
    assert sc.findItemIndex("alpha") == 0
    assert sc.findItemIndex("beta") == 1


def test_segmented_control_set_item_badge(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("Tab")
    sc.setItemBadge(0, "3")
    assert sc.getItemBadge(0) == "3"


def test_segmented_control_item_count_changed_signal(qtbot: QtBot) -> None:
    sc = Qlementine.SegmentedControl()
    with qtbot.waitSignal(sc.itemCountChanged):
        sc.addItem("A")


def test_segmented_control_current_index_changed_signal(qtbot: QtBot) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A")
    sc.addItem("B")
    with qtbot.waitSignal(sc.currentIndexChanged):
        sc.setCurrentIndex(1)


def test_segmented_control_current_data_changed_signal(qtbot: QtBot) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A", itemData="a")
    sc.addItem("B", itemData="b")
    with qtbot.waitSignal(sc.currentDataChanged):
        sc.setCurrentIndex(1)


def test_segmented_control_icon_size_changed_signal(qtbot: QtBot) -> None:
    sc = Qlementine.SegmentedControl()
    with qtbot.waitSignal(sc.iconSizeChanged):
        sc.setIconSize(QSize(32, 32))


def test_segmented_control_items_should_expand_changed_signal(qtbot: QtBot) -> None:
    sc = Qlementine.SegmentedControl()
    with qtbot.waitSignal(sc.itemsShouldExpandChanged):
        sc.setItemsShouldExpand(True)


# ============================================================
# NavigationBar
# ============================================================


def test_navigation_bar_create(qapp: QApplication) -> None:
    assert Qlementine.NavigationBar() is not None


def test_navigation_bar_add_items(qapp: QApplication) -> None:
    nb = Qlementine.NavigationBar()
    nb.addItem("Home")
    nb.addItem("Search")
    nb.addItem("Profile")
    assert nb.itemCount() == 3


def test_navigation_bar_set_current_index(qapp: QApplication) -> None:
    nb = Qlementine.NavigationBar()
    nb.addItem("A")
    nb.addItem("B")
    nb.setCurrentIndex(1)
    assert nb.currentIndex() == 1


def test_navigation_bar_get_set_item_text(qapp: QApplication) -> None:
    nb = Qlementine.NavigationBar()
    nb.addItem("Old")
    nb.setItemText(0, "New")
    assert nb.getItemText(0) == "New"


def test_navigation_bar_remove_item(qapp: QApplication) -> None:
    nb = Qlementine.NavigationBar()
    nb.addItem("A")
    nb.addItem("B")
    nb.removeItem(0)
    assert nb.itemCount() == 1
    assert nb.getItemText(0) == "B"


def test_navigation_bar_item_data(qapp: QApplication) -> None:
    nb = Qlementine.NavigationBar()
    nb.addItem("Home", itemData=42)
    assert nb.getItemData(0) == 42


def test_navigation_bar_move_navigation(qapp: QApplication) -> None:
    nb = Qlementine.NavigationBar()
    nb.addItem("A")
    nb.addItem("B")
    nb.addItem("C")
    nb.setCurrentIndex(0)
    nb.moveToNextItem()
    assert nb.currentIndex() == 1
    nb.moveToPreviousItem()
    assert nb.currentIndex() == 0


def test_navigation_bar_item_count_changed_signal(qtbot: QtBot) -> None:
    nb = Qlementine.NavigationBar()
    with qtbot.waitSignal(nb.itemCountChanged):
        nb.addItem("Home")


def test_navigation_bar_current_index_changed_signal(qtbot: QtBot) -> None:
    nb = Qlementine.NavigationBar()
    nb.addItem("A")
    nb.addItem("B")
    with qtbot.waitSignal(nb.currentIndexChanged):
        nb.setCurrentIndex(1)


# ============================================================
# AbstractItemListWidget (1.6 additions)
# ============================================================


class _PickySegmentedControl(Qlementine.SegmentedControl):
    def canSelectItem(self, index: int) -> bool:
        return index != 1

    def indexes(self) -> tuple[int, int, int]:
        return self.focusedIndex(), self.pressedIndex(), self.itemAtPos(QPoint(-5, -5))


def test_item_list_has_keyboard_focus(qapp: QApplication) -> None:
    sc = Qlementine.SegmentedControl()
    sc.addItem("A")
    assert sc.hasKeyboardFocus() is False


def test_item_list_can_select_item_override(qapp: QApplication) -> None:
    sc = _PickySegmentedControl()
    for text in "ABC":
        sc.addItem(text)
    sc.setCurrentIndex(1)
    assert sc.currentIndex() == 0
    sc.setCurrentIndex(2)
    assert sc.currentIndex() == 2
    assert sc.indexes() == (2, -1, -1)
    sc.updateFocusFrame()


def test_item_list_focus_out_event_declared() -> None:
    # on Windows, sip binds protected methods of an abstract class on its subclasses
    cls = Qlementine.SegmentedControl
    owner = next(c for c in cls.__mro__ if "focusOutEvent" in vars(c))
    assert issubclass(owner, Qlementine.AbstractItemListWidget)


# ============================================================
# EmptyState
# ============================================================


def test_empty_state_defaults(qapp: QApplication) -> None:
    es = Qlementine.EmptyState()
    assert es.icon().isNull()
    assert es.iconSize() == QSize(48, 48)
    assert es.title() == ""
    assert es.description() == ""


def test_empty_state_setters_and_signals(qtbot: QtBot) -> None:
    es = Qlementine.EmptyState()
    qtbot.addWidget(es)
    pixmap = QtWidgets.QApplication.style().standardPixmap(
        QtWidgets.QStyle.StandardPixmap.SP_FileIcon
    )
    with qtbot.waitSignal(es.iconChanged):
        es.setIcon(QIcon(pixmap))
    with qtbot.waitSignal(es.iconSizeChanged):
        es.setIconSize(QSize(64, 64))
    with qtbot.waitSignal(es.titleChanged):
        es.setTitle("Nothing here")
    with qtbot.waitSignal(es.descriptionChanged):
        es.setDescription("Add an item to get started")
    assert not es.icon().isNull()
    assert es.iconSize() == QSize(64, 64)
    assert es.title() == "Nothing here"
    assert es.description() == "Add an item to get started"


# ============================================================
# FlowLayout
# ============================================================


def _flow_layout(count: int) -> tuple[QWidget, Qlementine.FlowLayout]:
    host = QWidget()
    layout = Qlementine.FlowLayout(host)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setHorizontalSpacing(0)
    layout.setVerticalSpacing(0)
    for i in range(count):
        # plain frames: styles may shrink the layout rect of buttons
        frame = QtWidgets.QFrame()
        frame.setObjectName(f"f{i}")
        frame.setFixedSize(60, 20)
        layout.addWidget(frame)
    return host, layout


def test_flow_layout_defaults(qapp: QApplication) -> None:
    layout = Qlementine.FlowLayout()
    assert layout.count() == 0
    assert layout.horizontalSpacing() == -1
    assert layout.verticalSpacing() == -1
    assert layout.hasHeightForWidth() is True
    assert layout.expandingDirections() == Qt.Orientation(0)
    assert layout.itemAt(0) is None


def test_flow_layout_spacing(qapp: QApplication) -> None:
    layout = Qlementine.FlowLayout()
    layout.setHorizontalSpacing(7)
    layout.setVerticalSpacing(3)
    assert layout.horizontalSpacing() == 7
    assert layout.verticalSpacing() == 3


def test_flow_layout_wraps_items(qtbot: QtBot) -> None:
    host, layout = _flow_layout(4)
    qtbot.addWidget(host)
    assert layout.count() == 4
    assert layout.heightForWidth(1000) == 20
    # only two 60px wide items fit in 130px: two rows
    assert layout.heightForWidth(130) == 40
    assert layout.sizeHint().isValid()
    assert layout.minimumSize() == QSize(60, 20)


def test_flow_layout_item_at_take_at(qtbot: QtBot) -> None:
    host, layout = _flow_layout(3)
    qtbot.addWidget(host)
    assert layout.itemAt(1).widget().objectName() == "f1"
    item = layout.takeAt(0)
    assert item.widget().objectName() == "f0"
    assert layout.count() == 2
    assert layout.itemAt(0).widget().objectName() == "f1"


def test_flow_layout_take_at_returns_ownership(qapp: QApplication) -> None:
    class Spacer(QtWidgets.QSpacerItem): ...

    layout = Qlementine.FlowLayout()
    layout.addItem(Spacer(10, 10))
    gc.collect()
    ref = weakref.ref(layout.itemAt(0))
    assert ref() is not None  # kept alive by the layout
    layout.takeAt(0)
    gc.collect()
    assert ref() is None


def test_flow_layout_add_item(qtbot: QtBot) -> None:
    host = QWidget()
    qtbot.addWidget(host)
    layout = Qlementine.FlowLayout(host)
    layout.addItem(QtWidgets.QSpacerItem(10, 10))
    gc.collect()
    assert layout.count() == 1
    assert layout.itemAt(0).sizeHint() == QSize(10, 10)


# ============================================================
# GroupBox
# ============================================================


def test_group_box_create(qapp: QApplication) -> None:
    assert Qlementine.GroupBox().title() == ""
    gb = Qlementine.GroupBox("Title")
    assert gb.title() == "Title"
    assert gb.description() == ""
    assert gb.descriptionHeight(200) == 0


def test_group_box_description(qtbot: QtBot) -> None:
    gb = Qlementine.GroupBox("Title")
    qtbot.addWidget(gb)
    with qtbot.waitSignal(gb.descriptionChanged):
        gb.setDescription("A longer description of the group. " * 4)
    assert gb.description().startswith("A longer description")
    assert 0 < gb.descriptionHeight(400) < gb.descriptionHeight(100)


# ============================================================
# IconSelector
# ============================================================

_ICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16">'
    "<circle cx='8' cy='8' r='6'/></svg>"
)


def test_icon_selector_defaults(qapp: QApplication) -> None:
    selector = Qlementine.IconSelector()
    assert isinstance(selector, Qlementine.PopoverButton)
    assert selector.iconPath() == ""
    assert selector.iconDirectory() == ":/qlementine/icons/16"
    assert selector.searchPlaceholderText() == "Search..."
    assert selector.sizeHint().isValid()


def test_icon_selector_select_icon(qtbot: QtBot, tmp_path) -> None:
    icon_path = tmp_path / "circle.svg"
    icon_path.write_text(_ICON_SVG)
    selector = Qlementine.IconSelector()
    qtbot.addWidget(selector)
    with qtbot.waitSignal(selector.iconDirectoryChanged):
        selector.setIconDirectory(str(tmp_path))
    assert selector.iconDirectory() == str(tmp_path)
    with qtbot.waitSignal(selector.iconPathChanged) as blocker:
        selector.setIconPath(str(icon_path))
    assert blocker.args == [str(icon_path)]
    assert selector.iconPath() == str(icon_path)
    assert not selector.icon().isNull()


def test_icon_selector_search_placeholder(qtbot: QtBot) -> None:
    selector = Qlementine.IconSelector()
    qtbot.addWidget(selector)
    with qtbot.waitSignal(selector.searchPlaceholderTextChanged):
        selector.setSearchPlaceholderText("Find an icon")
    assert selector.searchPlaceholderText() == "Find an icon"


# ============================================================
# LoadingRing
# ============================================================


def test_loading_ring_defaults(qapp: QApplication) -> None:
    ring = Qlementine.LoadingRing()
    assert ring.indeterminate() is True
    assert (ring.minimum(), ring.maximum(), ring.value()) == (0, 100, 0)
    assert ring.sizeHint().isValid()
    assert ring.minimumSizeHint().isValid()


def test_loading_ring_determinate(qtbot: QtBot) -> None:
    ring = Qlementine.LoadingRing()
    qtbot.addWidget(ring)
    with qtbot.waitSignal(ring.indeterminateChanged):
        ring.setIndeterminate(False)
    with qtbot.waitSignal(ring.maximumChanged):
        ring.setMaximum(50)
    with qtbot.waitSignal(ring.valueChanged):
        ring.setValue(20)
    assert ring.indeterminate() is False
    assert ring.value() == 20
    # the value is clamped to the range
    ring.setValue(500)
    assert ring.value() == 50
    with qtbot.waitSignal(ring.minimumChanged):
        ring.setMinimum(10)
    assert ring.minimum() == 10


# ============================================================
# NavigationSidebar
# ============================================================


def test_navigation_sidebar_defaults(qapp: QApplication) -> None:
    sidebar = Qlementine.NavigationSidebar()
    assert isinstance(sidebar, Qlementine.NavigationBar)
    assert sidebar.compact() is False
    assert sidebar.expandedWidth() == 0
    assert sidebar.headerWidget() is None
    assert sidebar.footerWidget() is None


def test_navigation_sidebar_items(qapp: QApplication) -> None:
    sidebar = Qlementine.NavigationSidebar()
    home = sidebar.addItem("Home")
    section = sidebar.addSection("Section")
    docs = sidebar.addItem("Docs")
    child = sidebar.addChildItem(docs, "Child", QIcon(), "3", "child-data")
    separator = sidebar.addSeparator()
    settings = sidebar.addBottomItem("Settings", itemData="settings")
    bottom_separator = sidebar.addBottomSeparator()
    assert [home, section, docs, child, separator, settings, bottom_separator] == list(
        range(7)
    )
    assert sidebar.itemCount() == 7
    assert sidebar.getItemText(child) == "Child"
    assert sidebar.getItemBadge(child) == "3"
    assert sidebar.getItemData(child) == "child-data"
    assert sidebar.findItemIndex("settings") == settings
    assert sidebar.sizeHint().isValid()

    # sections and separators cannot be selected
    assert sidebar.currentIndex() == home
    sidebar.setCurrentIndex(section)
    assert sidebar.currentIndex() == home
    sidebar.setCurrentIndex(separator)
    assert sidebar.currentIndex() == home
    sidebar.setCurrentIndex(settings)
    assert sidebar.currentIndex() == settings


def test_navigation_sidebar_expand_item(qtbot: QtBot) -> None:
    sidebar = Qlementine.NavigationSidebar()
    qtbot.addWidget(sidebar)
    parent = sidebar.addItem("Parent")
    sidebar.addChildItem(parent, "Child")
    assert sidebar.isItemExpanded(parent) is False
    with qtbot.waitSignal(sidebar.itemExpandedChanged) as blocker:
        sidebar.setItemExpanded(parent, True)
    assert blocker.args == [parent]
    assert sidebar.isItemExpanded(parent) is True


def test_navigation_sidebar_remove_item(qtbot: QtBot) -> None:
    sidebar = Qlementine.NavigationSidebar()
    qtbot.addWidget(sidebar)
    removed: list[int] = []
    sidebar.itemAboutToBeRemoved.connect(removed.append)
    first = sidebar.addItem("A")
    parent = sidebar.addItem("B")
    sidebar.addChildItem(parent, "C")
    sidebar.removeItem(first)
    assert removed == [first]
    assert sidebar.itemCount() == 2
    assert sidebar.getItemText(0) == "B"
    # removing an item also removes its children
    sidebar.removeItem(0)
    assert sidebar.itemCount() == 0


def test_navigation_sidebar_compact(qtbot: QtBot) -> None:
    sidebar = Qlementine.NavigationSidebar()
    qtbot.addWidget(sidebar)
    with qtbot.waitSignal(sidebar.compactChanged):
        sidebar.setCompact(True)
    assert sidebar.compact() is True
    sidebar.toggleCompact()
    assert sidebar.compact() is False
    with qtbot.waitSignal(sidebar.expandedWidthChanged):
        sidebar.setExpandedWidth(300)
    assert sidebar.expandedWidth() == 300


def test_navigation_sidebar_header_footer(qtbot: QtBot) -> None:
    sidebar = Qlementine.NavigationSidebar()
    qtbot.addWidget(sidebar)
    with qtbot.waitSignal(sidebar.headerWidgetChanged):
        sidebar.setHeaderWidget(QtWidgets.QLabel("header"))
    with qtbot.waitSignal(sidebar.footerWidgetChanged):
        sidebar.setFooterWidget(QtWidgets.QLabel("footer"))
    # the sidebar owns the widgets
    gc.collect()
    assert sidebar.headerWidget().text() == "header"
    assert sidebar.footerWidget().text() == "footer"
    assert sidebar.headerWidget().parent() is sidebar
    sidebar.setHeaderWidget(None)
    assert sidebar.headerWidget() is None


# ============================================================
# NavigationView
# ============================================================


def test_navigation_view_defaults(qapp: QApplication) -> None:
    view = Qlementine.NavigationView()
    assert isinstance(view.sidebar(), Qlementine.NavigationSidebar)
    assert isinstance(view.stackedWidget(), QtWidgets.QStackedWidget)
    assert view.currentIndex() == -1
    assert view.currentPage() is None
    assert view.autoCompactWidth() == 0
    assert view.contentFooterWidget() is None


def test_navigation_view_pages(qtbot: QtBot) -> None:
    view = Qlementine.NavigationView()
    qtbot.addWidget(view)
    one = view.addPage(QtWidgets.QLabel("one"), "One")
    two = view.addPage(QtWidgets.QLabel("two"), "Two", QIcon(), "9")
    kid = view.addChildPage(two, QtWidgets.QLabel("kid"), "Kid")
    bottom = view.addBottomPage(QtWidgets.QLabel("bottom"), "Bottom")
    # the view owns the pages
    gc.collect()
    assert [one, two, kid, bottom] == [0, 1, 2, 3]
    assert view.sidebar().itemCount() == 4
    assert view.sidebar().getItemBadge(two) == "9"
    assert view.stackedWidget().count() == 4
    assert [view.page(i).text() for i in range(4)] == ["one", "two", "kid", "bottom"]
    assert view.page(99) is None

    assert view.currentIndex() == one
    with qtbot.waitSignal(view.currentIndexChanged):
        view.setCurrentIndex(two)
    assert view.currentPage().text() == "two"
    assert view.stackedWidget().currentWidget() is view.currentPage()
    # selecting an item in the sidebar shows its page
    view.sidebar().setCurrentIndex(bottom)
    assert view.currentPage().text() == "bottom"

    view.removePage(bottom)
    assert view.sidebar().itemCount() == 3


def test_navigation_view_auto_compact_and_footer(qtbot: QtBot) -> None:
    view = Qlementine.NavigationView()
    qtbot.addWidget(view)
    with qtbot.waitSignal(view.autoCompactWidthChanged):
        view.setAutoCompactWidth(500)
    assert view.autoCompactWidth() == 500
    with qtbot.waitSignal(view.contentFooterWidgetChanged):
        view.setContentFooterWidget(QtWidgets.QPushButton("Apply"))
    gc.collect()
    assert view.contentFooterWidget().text() == "Apply"


# ============================================================
# PageDots
# ============================================================


def test_page_dots(qtbot: QtBot) -> None:
    dots = Qlementine.PageDots()
    qtbot.addWidget(dots)
    assert (dots.count(), dots.currentIndex()) == (0, 0)
    with qtbot.waitSignal(dots.countChanged):
        dots.setCount(5)
    with qtbot.waitSignal(dots.currentIndexChanged):
        dots.setCurrentIndex(3)
    assert (dots.count(), dots.currentIndex()) == (5, 3)
    assert dots.sizeHint().width() > 0
    assert dots.minimumSizeHint().isValid()
    # the current index is clamped to the number of pages
    dots.setCurrentIndex(99)
    assert dots.currentIndex() == 4
    dots.setCount(2)
    assert dots.currentIndex() == 1


# ============================================================
# PillButton
# ============================================================


def test_pill_button_constructors(qapp: QApplication) -> None:
    assert Qlementine.PillButton().text() == ""
    assert Qlementine.PillButton("Text").text() == "Text"
    parent = QWidget()
    button = Qlementine.PillButton(QIcon(), "Icon", parent)
    assert button.text() == "Icon"
    assert button.parent() is parent


def test_pill_button_badge(qtbot: QtBot) -> None:
    button = Qlementine.PillButton("Inbox")
    qtbot.addWidget(button)
    assert button.isBadgeVisible() is False
    with qtbot.waitSignal(button.badgeVisibleChanged):
        button.setBadgeVisible(True)
    assert button.isBadgeVisible() is True
    assert button.sizeHint().isValid()
    assert button.minimumSizeHint().isValid()


# ============================================================
# RankingControl
# ============================================================


def test_ranking_control_defaults(qapp: QApplication) -> None:
    ranking = Qlementine.RankingControl()
    assert ranking.maximum() == 5
    assert ranking.value() == 0.0
    assert ranking.placeholderValue() == 0.0
    assert ranking.halfStepsEnabled() is False
    assert ranking.readOnly() is False
    assert ranking.clearEnabled() is True
    assert ranking.sizeHint().isValid()
    assert ranking.minimumSizeHint().isValid()


def test_ranking_control_value(qtbot: QtBot) -> None:
    ranking = Qlementine.RankingControl()
    qtbot.addWidget(ranking)
    with qtbot.waitSignal(ranking.valueChanged) as blocker:
        ranking.setValue(3.5)
    # rounded to a full star unless half steps are enabled
    assert blocker.args == [4.0]
    assert ranking.value() == 4.0
    with qtbot.waitSignal(ranking.halfStepsEnabledChanged):
        ranking.setHalfStepsEnabled(True)
    ranking.setValue(3.5)
    assert ranking.value() == 3.5
    # clamped to the maximum
    ranking.setValue(99)
    assert ranking.value() == 5.0
    with qtbot.waitSignal(ranking.maximumChanged):
        ranking.setMaximum(3)
    assert ranking.value() == 3.0


def test_ranking_control_options(qtbot: QtBot) -> None:
    ranking = Qlementine.RankingControl()
    qtbot.addWidget(ranking)
    with qtbot.waitSignal(ranking.placeholderValueChanged):
        ranking.setPlaceholderValue(2.0)
    with qtbot.waitSignal(ranking.readOnlyChanged):
        ranking.setReadOnly(True)
    with qtbot.waitSignal(ranking.clearEnabledChanged):
        ranking.setClearEnabled(False)
    assert ranking.placeholderValue() == 2.0
    assert ranking.readOnly() is True
    assert ranking.clearEnabled() is False


# ============================================================
# Sheet
# ============================================================


def _sheet_buttons(sheet: QtWidgets.QDialog) -> dict[str, QtWidgets.QPushButton]:
    return {b.text(): b for b in sheet.findChildren(QtWidgets.QPushButton)}


def test_sheet_defaults(qapp: QApplication) -> None:
    sheet = Qlementine.Sheet()
    assert isinstance(sheet, QtWidgets.QDialog)
    assert sheet.title() == ""
    assert sheet.contentWidget() is None
    assert sheet.primaryButtonText() == ""
    assert sheet.secondaryButtonText() == ""
    assert sheet.closeButtonText() == ""
    assert sheet.primaryButtonEnabled() is True
    assert sheet.secondaryButtonEnabled() is True
    assert sheet.primaryButtonClosesSheet() is True
    assert sheet.secondaryButtonClosesSheet() is True
    assert sheet.defaultButton() == Qlementine.Sheet.Button.Primary
    assert sheet.overlayEnabled() is True
    assert sheet.contentMarginsEnabled() is True


def test_sheet_setters_and_signals(qtbot: QtBot) -> None:
    sheet = Qlementine.Sheet()
    qtbot.addWidget(sheet)
    for signal, setter, getter, value in [
        ("titleChanged", "setTitle", "title", "Title"),
        ("primaryButtonTextChanged", "setPrimaryButtonText", "primaryButtonText", "OK"),
        (
            "secondaryButtonTextChanged",
            "setSecondaryButtonText",
            "secondaryButtonText",
            "Other",
        ),
        ("closeButtonTextChanged", "setCloseButtonText", "closeButtonText", "Close"),
        (
            "primaryButtonEnabledChanged",
            "setPrimaryButtonEnabled",
            "primaryButtonEnabled",
            False,
        ),
        (
            "secondaryButtonEnabledChanged",
            "setSecondaryButtonEnabled",
            "secondaryButtonEnabled",
            False,
        ),
        (
            "primaryButtonClosesSheetChanged",
            "setPrimaryButtonClosesSheet",
            "primaryButtonClosesSheet",
            False,
        ),
        (
            "secondaryButtonClosesSheetChanged",
            "setSecondaryButtonClosesSheet",
            "secondaryButtonClosesSheet",
            False,
        ),
        (
            "defaultButtonChanged",
            "setDefaultButton",
            "defaultButton",
            Qlementine.Sheet.Button.Close,
        ),
        ("overlayEnabledChanged", "setOverlayEnabled", "overlayEnabled", False),
        (
            "contentMarginsEnabledChanged",
            "setContentMarginsEnabled",
            "contentMarginsEnabled",
            False,
        ),
    ]:
        with qtbot.waitSignal(getattr(sheet, signal)):
            getattr(sheet, setter)(value)
        assert getattr(sheet, getter)() == value


def test_sheet_content_widget(qtbot: QtBot) -> None:
    sheet = Qlementine.Sheet()
    qtbot.addWidget(sheet)
    with qtbot.waitSignal(sheet.contentWidgetChanged):
        sheet.setContentWidget(QtWidgets.QLabel("content"))
    # the sheet owns its content
    gc.collect()
    assert sheet.contentWidget().text() == "content"
    assert sheet.contentWidget().parent() is sheet


def test_sheet_buttons(qtbot: QtBot) -> None:
    sheet = Qlementine.Sheet()
    qtbot.addWidget(sheet)
    sheet.setPrimaryButtonText("OK")
    sheet.setSecondaryButtonText("Other")
    sheet.setCloseButtonText("Close")
    buttons = _sheet_buttons(sheet)

    # the sheet stays open: only the signal is emitted
    sheet.setPrimaryButtonClosesSheet(False)
    with qtbot.waitSignal(sheet.primaryButtonClicked):
        buttons["OK"].click()
    assert sheet.result() == Qlementine.Sheet.Result.None_.value

    with qtbot.waitSignal(sheet.secondaryButtonClicked):
        buttons["Other"].click()
    assert sheet.result() == Qlementine.Sheet.Result.Secondary.value

    with qtbot.waitSignal(sheet.closeButtonClicked):
        buttons["Close"].click()
    assert sheet.result() == Qlementine.Sheet.Result.None_.value

    sheet.setPrimaryButtonEnabled(False)
    assert buttons["OK"].isEnabled() is False


def test_sheet_show_message(qtbot: QtBot) -> None:
    parent = QWidget()
    qtbot.addWidget(parent)
    parent.resize(400, 300)
    parent.show()
    qtbot.waitExposed(parent)
    seen: list[tuple[str, list[str]]] = []

    def accept() -> None:
        # PyQt6 wraps the sheet created by showMessage() as a plain QDialog
        for widget in QApplication.topLevelWidgets():
            if isinstance(widget, QtWidgets.QDialog) and widget.isVisible():
                seen.append((widget.property("title"), sorted(_sheet_buttons(widget))))
                widget.accept()

    QTimer.singleShot(200, accept)
    result = Qlementine.Sheet.showMessage(
        parent, "Title", "Message", "OK", "Cancel", "Other", Qt.TextFormat.PlainText
    )
    assert result == Qlementine.Sheet.Result.Primary
    assert seen[0][0] == "Title"
    assert {"OK", "Cancel", "Other"} <= set(seen[0][1])


# ============================================================
# TitleBar
# ============================================================


def _title_bar(qtbot: QtBot) -> Qlementine.TitleBar:
    """A title bar with a menu button on the left and three buttons on the right."""
    title_bar = Qlementine.TitleBar()
    qtbot.addWidget(title_bar)
    layout = Qlementine.CaptionButtonLayout()
    layout.left = [Qlementine.CaptionButton.Menu]
    layout.right = [
        Qlementine.CaptionButton.Minimize,
        Qlementine.CaptionButton.Maximize,
        Qlementine.CaptionButton.Close,
    ]
    title_bar.setCaptionButtonLayout(layout)
    title_bar.setCaptionButtonsVisible(True)
    title_bar.resize(400, title_bar.sizeHint().height())
    return title_bar


def test_caption_button_layout(qapp: QApplication) -> None:
    layout = Qlementine.CaptionButtonLayout()
    assert layout.left == []
    assert layout.right == []
    layout.left = [Qlementine.CaptionButton.Close, Qlementine.CaptionButton.Minimize]
    layout.right = (Qlementine.CaptionButton.Menu,)
    assert layout.left == [
        Qlementine.CaptionButton.Close,
        Qlementine.CaptionButton.Minimize,
    ]
    assert layout.right == [Qlementine.CaptionButton.Menu]
    with pytest.raises(TypeError):
        layout.left = ["Close"]


def test_title_bar_defaults(qapp: QApplication) -> None:
    title_bar = Qlementine.TitleBar()
    assert title_bar.title() == ""
    assert title_bar.contentWidget() is None
    assert title_bar.titleBarStyle() == Qlementine.TitleBarStyle.Qlementine
    assert (title_bar.leftInset(), title_bar.rightInset()) == (0, 0)
    assert title_bar.leadingWidth() == 0
    assert title_bar.contentAfterLeading() is True
    assert title_bar.sizeHint().height() == Qlementine.Theme().titleBarHeight
    assert title_bar.minimumSizeHint().isValid()


def test_title_bar_properties(qtbot: QtBot) -> None:
    title_bar = Qlementine.TitleBar()
    qtbot.addWidget(title_bar)
    with qtbot.waitSignal(title_bar.titleChanged):
        title_bar.setTitle("Window")
    assert title_bar.title() == "Window"
    title_bar.setTitleBarStyle(Qlementine.TitleBarStyle.Adwaita)
    assert title_bar.titleBarStyle() == Qlementine.TitleBarStyle.Adwaita
    title_bar.setCaptionButtonsVisible(True)
    with qtbot.waitSignal(title_bar.captionButtonsVisibleChanged):
        title_bar.setCaptionButtonsVisible(False)
    assert title_bar.captionButtonsVisible() is False
    title_bar.setSystemInsets(70, 10)
    assert (title_bar.leftInset(), title_bar.rightInset()) == (70, 10)
    title_bar.setLeadingWidth(120)
    assert title_bar.leadingWidth() == 120
    title_bar.setContentAfterLeading(False)
    assert title_bar.contentAfterLeading() is False


def test_title_bar_caption_buttons(qtbot: QtBot) -> None:
    title_bar = _title_bar(qtbot)
    layout = title_bar.captionButtonLayout()
    assert layout.left == [Qlementine.CaptionButton.Menu]
    assert layout.right[-1] == Qlementine.CaptionButton.Close

    close_rect = title_bar.captionButtonRect(Qlementine.CaptionButton.Close)
    assert not close_rect.isEmpty()
    assert title_bar.rect().contains(close_rect)
    assert (
        title_bar.captionButtonAt(close_rect.center()) == Qlementine.CaptionButton.Close
    )
    middle = title_bar.rect().center()
    assert title_bar.captionButtonAt(middle) is None
    assert title_bar.isDragArea(middle) is True
    assert title_bar.isDragArea(close_rect.center()) is False

    # a button that is not in the layout is not displayed
    layout.left = []
    title_bar.setCaptionButtonLayout(layout)
    assert title_bar.captionButtonRect(Qlementine.CaptionButton.Menu).isEmpty()


def test_title_bar_hovered_pressed_caption_button(qtbot: QtBot) -> None:
    title_bar = _title_bar(qtbot)
    title_bar.setHoveredCaptionButton(Qlementine.CaptionButton.Close)
    title_bar.setPressedCaptionButton(Qlementine.CaptionButton.Close)
    title_bar.setHoveredCaptionButton(None)
    title_bar.setPressedCaptionButton(None)
    with pytest.raises(TypeError):
        title_bar.setHoveredCaptionButton("Close")


def test_title_bar_signals(qtbot: QtBot) -> None:
    title_bar = _title_bar(qtbot)
    title_bar.show()
    qtbot.waitExposed(title_bar)
    for signal, button in [
        (title_bar.closeRequested, Qlementine.CaptionButton.Close),
        (title_bar.minimizeRequested, Qlementine.CaptionButton.Minimize),
        (title_bar.maximizeRequested, Qlementine.CaptionButton.Maximize),
        (title_bar.menuRequested, Qlementine.CaptionButton.Menu),
    ]:
        with qtbot.waitSignal(signal) as blocker:
            qtbot.mouseClick(
                title_bar,
                Qt.MouseButton.LeftButton,
                pos=title_bar.captionButtonRect(button).center(),
            )
    # menuRequested has the global position of the menu
    assert isinstance(blocker.args[0], QPoint)
    with qtbot.waitSignal(title_bar.doubleClicked):
        qtbot.mouseDClick(
            title_bar, Qt.MouseButton.LeftButton, pos=title_bar.rect().center()
        )


def test_title_bar_move_requested(qtbot: QtBot) -> None:
    title_bar = _title_bar(qtbot)
    start = QPointF(title_bar.rect().center())
    end = start + QPointF(QApplication.startDragDistance() + 5, 0)
    left, none = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
    with qtbot.waitSignal(title_bar.moveRequested):
        for type_, pos, button in [
            (QtCore.QEvent.Type.MouseButtonPress, start, left),
            (QtCore.QEvent.Type.MouseMove, end, none),
        ]:
            event = QtGui.QMouseEvent(
                type_, pos, pos, button, left, Qt.KeyboardModifier.NoModifier
            )
            QApplication.sendEvent(title_bar, event)


def test_title_bar_content_widget_hit_test(qtbot: QtBot) -> None:
    title_bar = _title_bar(qtbot)
    title_bar.setContentWidget(QtWidgets.QPushButton("content"))
    # the title bar owns its content
    gc.collect()
    button = title_bar.contentWidget()
    assert button.text() == "content"
    title_bar.show()
    qtbot.waitExposed(title_bar)

    center = button.mapTo(title_bar, button.rect().center())
    assert title_bar.isDragArea(center) is False
    title_bar.setHitTestVisible(button, False)
    assert title_bar.isDragArea(center) is True
    title_bar.setHitTestVisible(button, True)
    assert title_bar.isDragArea(center) is False


# ============================================================
# UnifiedWindow
# ============================================================


def test_unified_window_defaults(qapp: QApplication) -> None:
    window = Qlementine.UnifiedWindow()
    assert isinstance(window.titleBar(), Qlementine.TitleBar)
    assert window.centralWidget() is None
    assert window.statusBar() is None
    assert window.leadingWidget() is None
    assert window.contentCornerRadius() == 0
    assert window.contentInsetEdges() == Qt.Edge.TopEdge | Qt.Edge.LeftEdge


def test_unified_window_content(qtbot: QtBot) -> None:
    window = Qlementine.UnifiedWindow()
    qtbot.addWidget(window)
    window.setCentralWidget(QtWidgets.QLabel("central"))
    window.setLeadingWidget(QtWidgets.QLabel("leading"))
    window.setStatusBar(QtWidgets.QStatusBar())
    # the window owns its widgets
    gc.collect()
    assert window.centralWidget().text() == "central"
    assert window.leadingWidget().text() == "leading"
    assert isinstance(window.statusBar(), QtWidgets.QStatusBar)

    window.setContentCornerRadius(8)
    assert window.contentCornerRadius() == 8
    edges = Qt.Edge.TopEdge | Qt.Edge.BottomEdge
    window.setContentInsetEdges(edges)
    assert window.contentInsetEdges() == edges

    window.setCentralWidget(None)
    assert window.centralWidget() is None


# ============================================================
# Painting
# ============================================================


def _make_navigation_view() -> QWidget:
    view = Qlementine.NavigationView()
    view.sidebar().addSection("Section")
    view.addPage(QtWidgets.QLabel("one"), "One")
    view.addBottomPage(QtWidgets.QLabel("two"), "Two")
    return view


def _make_unified_window() -> QWidget:
    window = Qlementine.UnifiedWindow()
    window.titleBar().setTitle("Window")
    window.setCentralWidget(QtWidgets.QLabel("central"))
    window.setLeadingWidget(QtWidgets.QLabel("leading"))
    window.setStatusBar(QtWidgets.QStatusBar())
    return window


def _make_ranking_control() -> QWidget:
    ranking = Qlementine.RankingControl()
    ranking.setHalfStepsEnabled(True)
    ranking.setValue(2.5)
    return ranking


def _make_page_dots() -> QWidget:
    dots = Qlementine.PageDots()
    dots.setCount(4)
    return dots


def _make_empty_state() -> QWidget:
    empty_state = Qlementine.EmptyState()
    empty_state.setTitle("Nothing here")
    empty_state.setDescription("Add an item to get started")
    return empty_state


def _make_group_box() -> QWidget:
    group_box = Qlementine.GroupBox("Title")
    group_box.setDescription("Description")
    return group_box


def _make_sheet() -> QWidget:
    sheet = Qlementine.Sheet()
    sheet.setTitle("Title")
    sheet.setContentWidget(QtWidgets.QLabel("content"))
    sheet.setPrimaryButtonText("OK")
    sheet.setCloseButtonText("Cancel")
    return sheet


@pytest.mark.parametrize(
    "factory",
    [
        _make_empty_state,
        _make_group_box,
        Qlementine.IconSelector,
        Qlementine.LoadingRing,
        _make_navigation_view,
        _make_page_dots,
        lambda: Qlementine.PillButton("Pill"),
        _make_ranking_control,
        _make_sheet,
        lambda: _flow_layout(6)[0],
        Qlementine.TitleBar,
        _make_unified_window,
    ],
    ids=[
        "EmptyState",
        "GroupBox",
        "IconSelector",
        "LoadingRing",
        "NavigationView",
        "PageDots",
        "PillButton",
        "RankingControl",
        "Sheet",
        "FlowLayout",
        "TitleBar",
        "UnifiedWindow",
    ],
)
def test_paint_new_widgets(qlementine_app: QApplication, qtbot: QtBot, factory) -> None:
    widget = factory()
    qtbot.addWidget(widget)
    widget.resize(400, 300)
    widget.show()
    qtbot.waitExposed(widget)
    assert not widget.grab().isNull()
    widget.close()


@pytest.mark.parametrize(
    ("cls", "setup"),
    [
        (Qlementine.PillButton, lambda w: w.setText("Pill")),
        (Qlementine.PageDots, lambda w: w.setCount(4)),
        (Qlementine.RankingControl, lambda w: w.setValue(3)),
    ],
    ids=["PillButton", "PageDots", "RankingControl"],
)
def test_subclass_super_paint_event(qlementine_app: QApplication, cls, setup) -> None:
    """A subclass calling `super().paintEvent()` gets the widget's own painting."""

    class Sub(cls):
        def paintEvent(self, event) -> None:
            super().paintEvent(event)

    images = []
    for widget in (cls(), Sub()):
        setup(widget)
        widget.resize(120, 40)
        images.append(widget.grab().toImage())
    assert images[0] == images[1]


# protected event handlers that upstream overrides in 1.6
_EVENT_HANDLERS = {
    "EmptyState": "childEvent",
    "GroupBox": "changeEvent resizeEvent showEvent",
    "LoadingRing": "hideEvent paintEvent showEvent",
    "NavigationSidebar": "event keyPressEvent mouseReleaseEvent paintEvent wheelEvent",
    "NavigationView": "eventFilter resizeEvent showEvent",
    "PageDots": "focusInEvent focusOutEvent keyPressEvent mousePressEvent paintEvent",
    "PillButton": "paintEvent",
    "Popover": "changeEvent",
    "RankingControl": (
        "focusInEvent focusOutEvent keyPressEvent leaveEvent mouseMoveEvent "
        "mousePressEvent paintEvent"
    ),
    "Sheet": "changeEvent eventFilter hideEvent paintEvent resizeEvent showEvent",
    "ThemeManager": "eventFilter",
    "TitleBar": (
        "event leaveEvent mouseDoubleClickEvent mouseMoveEvent mousePressEvent "
        "mouseReleaseEvent paintEvent resizeEvent"
    ),
    "UnifiedWindow": "event paintEvent",
}


@pytest.mark.parametrize("name", _EVENT_HANDLERS)
def test_event_handlers_declared(name: str) -> None:
    """Handlers must be bound on the class itself.

    Otherwise `super().<handler>()` in a Python subclass skips the C++ override.
    """
    cls = getattr(Qlementine, name)
    missing = [
        handler
        for handler in _EVENT_HANDLERS[name].split()
        if getattr(cls, handler) and handler not in vars(cls)
    ]
    assert not missing
