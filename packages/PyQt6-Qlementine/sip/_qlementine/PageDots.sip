namespace oclero
{
namespace qlementine
{

class PageDots : QWidget
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/PageDots.hpp>
%End

public:
    explicit PageDots(QWidget* parent /TransferThis/ = nullptr);

    int count() const;
    int currentIndex() const;

    QSize minimumSizeHint() const;
    QSize sizeHint() const;

public slots:
    void setCount(int count);
    void setCurrentIndex(int index);

signals:
    void countChanged();
    void currentIndexChanged();

protected:
    virtual void paintEvent(QPaintEvent* evt);
    virtual void mousePressEvent(QMouseEvent* evt);
    virtual void keyPressEvent(QKeyEvent* evt);
    virtual void focusInEvent(QFocusEvent* evt);
    virtual void focusOutEvent(QFocusEvent* evt);
};

};
};
