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
};

};
};
