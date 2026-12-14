namespace oclero
{
namespace qlementine
{

class EmptyState : QWidget
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/EmptyState.hpp>
%End

public:
    explicit EmptyState(QWidget* parent /TransferThis/ = nullptr);

    const QIcon& icon() const;
    const QSize& iconSize() const;
    QString title() const;
    QString description() const;

public slots:
    void setIcon(const QIcon& icon);
    void setIconSize(const QSize& iconSize);
    void setTitle(const QString& title);
    void setDescription(const QString& description);

signals:
    void iconChanged();
    void iconSizeChanged();
    void titleChanged();
    void descriptionChanged();

protected:
    virtual void childEvent(QChildEvent* evt);
};

};
};
