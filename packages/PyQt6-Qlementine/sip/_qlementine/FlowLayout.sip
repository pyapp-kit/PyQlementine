namespace oclero
{
namespace qlementine
{

class FlowLayout : QLayout
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/FlowLayout.hpp>
%End

public:
    explicit FlowLayout(QWidget* parent /TransferThis/ = nullptr);
    virtual ~FlowLayout();

    int horizontalSpacing() const;
    void setHorizontalSpacing(int spacing);

    int verticalSpacing() const;
    void setVerticalSpacing(int spacing);

    virtual void addItem(QLayoutItem* item /Transfer/);
    virtual int count() const;
    virtual QLayoutItem* itemAt(int index) const;
    virtual QLayoutItem* takeAt(int index) /TransferBack/;
    virtual Qt::Orientations expandingDirections() const;
    virtual bool hasHeightForWidth() const;
    virtual int heightForWidth(int width) const;
    virtual void setGeometry(const QRect& rect);
    virtual QSize minimumSize() const;
    virtual QSize sizeHint() const;
};

};
};
