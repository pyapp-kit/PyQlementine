namespace oclero
{
namespace qlementine
{

class LoadingRing : QWidget
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/LoadingRing.hpp>
%End

public:
    explicit LoadingRing(QWidget* parent /TransferThis/ = nullptr);

    bool indeterminate() const;
    int minimum() const;
    int maximum() const;
    int value() const;

    QSize minimumSizeHint() const;
    QSize sizeHint() const;

public slots:
    void setIndeterminate(bool);
    void setMinimum(int);
    void setMaximum(int);
    void setValue(int);

signals:
    void indeterminateChanged();
    void minimumChanged();
    void maximumChanged();
    void valueChanged();

protected:
    virtual void paintEvent(QPaintEvent* evt);
    virtual void showEvent(QShowEvent* evt);
    virtual void hideEvent(QHideEvent* evt);
};

};
};
