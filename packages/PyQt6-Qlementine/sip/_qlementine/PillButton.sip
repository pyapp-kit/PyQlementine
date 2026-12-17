namespace oclero
{
namespace qlementine
{

class PillButton : QPushButton
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/PillButton.hpp>
%End

public:
    explicit PillButton(QWidget* parent /TransferThis/ = nullptr);
    explicit PillButton(const QString& text, QWidget* parent /TransferThis/ = nullptr);
    PillButton(const QIcon& icon, const QString& text, QWidget* parent /TransferThis/ = nullptr);

    bool isBadgeVisible() const;

    QSize sizeHint() const;
    QSize minimumSizeHint() const;

public slots:
    void setBadgeVisible(bool visible);

signals:
    void badgeVisibleChanged();

protected:
    virtual void paintEvent(QPaintEvent* e);
};

};
};
