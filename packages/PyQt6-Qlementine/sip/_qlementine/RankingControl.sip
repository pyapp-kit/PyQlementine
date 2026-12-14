namespace oclero
{
namespace qlementine
{

class RankingControl : QWidget
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/RankingControl.hpp>
%End

public:
    explicit RankingControl(QWidget* parent /TransferThis/ = nullptr);

    int maximum() const;
    double value() const;
    double placeholderValue() const;
    bool halfStepsEnabled() const;
    bool readOnly() const;
    bool clearEnabled() const;

    QSize minimumSizeHint() const;
    QSize sizeHint() const;

public slots:
    void setMaximum(int maximum);
    void setValue(double value);
    void setPlaceholderValue(double placeholderValue);
    void setHalfStepsEnabled(bool enabled);
    void setReadOnly(bool readOnly);
    void setClearEnabled(bool enabled);

signals:
    void maximumChanged();
    void valueChanged(double value);
    void placeholderValueChanged();
    void halfStepsEnabledChanged();
    void readOnlyChanged();
    void clearEnabledChanged();

protected:
    virtual void paintEvent(QPaintEvent* evt);
    virtual void mouseMoveEvent(QMouseEvent* evt);
    virtual void mousePressEvent(QMouseEvent* evt);
    virtual void leaveEvent(QEvent* evt);
    virtual void keyPressEvent(QKeyEvent* evt);
    virtual void focusInEvent(QFocusEvent* evt);
    virtual void focusOutEvent(QFocusEvent* evt);
};

};
};
