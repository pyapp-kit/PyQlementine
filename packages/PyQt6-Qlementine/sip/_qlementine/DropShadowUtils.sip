namespace oclero
{
namespace qlementine
{

%TypeHeaderCode
#include <oclero/qlementine/utils/DropShadowUtils.hpp>
%End

QPixmap getDropShadowPixmap(const QPixmap& input, double blurRadius, const QColor& color = QColor(0, 0, 0));
QPixmap getDropShadowPixmap(const QSize& size, double borderRadius, double blurRadius, const QColor& color = QColor(0, 0, 0));
QPixmap getDropShadowPixmap(const QSize& size, double borderRadius, double blurRadius, const QColor& color, double pixelRatio);
void drawRoundedRectDropShadow(QPainter* p, const QRectF& rect, double borderRadius, double blurRadius, const QColor& color = QColor(0, 0, 0));
int blurRadiusNecessarySpace(double blurRadius);

};
};
