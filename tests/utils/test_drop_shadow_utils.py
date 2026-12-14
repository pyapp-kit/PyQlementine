"""Tests for DropShadowUtils free functions."""

from __future__ import annotations

from _qt_compat import QColor, Qlementine, QSize, QtCore, QtGui


def test_get_drop_shadow_pixmap_pixel_ratio(qapp):
    size, radius, blur = QSize(32, 32), 4.0, 6.0
    color = QColor(0, 0, 0)
    x1 = Qlementine.utils.getDropShadowPixmap(size, radius, blur, color, 1.0)
    x2 = Qlementine.utils.getDropShadowPixmap(size, radius, blur, color, 2.0)
    assert x2.devicePixelRatio() == 2.0
    assert x2.size() == x1.size() * 2
    # the result is padded around the rectangle for the blur
    assert x1.width() > size.width()


def test_draw_rounded_rect_drop_shadow(qapp):
    image = QtGui.QImage(100, 100, QtGui.QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(QColor(0, 0, 0, 0))
    painter = QtGui.QPainter(image)
    Qlementine.utils.drawRoundedRectDropShadow(
        painter, QtCore.QRectF(30, 30, 40, 40), 4.0, 8.0, QColor(255, 0, 0)
    )
    painter.end()
    assert image.pixelColor(50, 50).alpha() > 0
    # the blur overflows the rectangle
    assert image.pixelColor(27, 50).alpha() > 0
    assert image.pixelColor(2, 2).alpha() == 0


def test_draw_rounded_rect_drop_shadow_default_color(qapp):
    image = QtGui.QImage(60, 60, QtGui.QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(QColor(0, 0, 0, 0))
    painter = QtGui.QPainter(image)
    Qlementine.utils.drawRoundedRectDropShadow(
        painter, QtCore.QRectF(20, 20, 20, 20), 2.0, 4.0
    )
    painter.end()
    assert image.pixelColor(30, 30).alpha() > 0
