namespace oclero
{
namespace qlementine
{

class GroupBox : QGroupBox
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/GroupBox.hpp>
%End

public:
    explicit GroupBox(QWidget* parent /TransferThis/ = nullptr);
    explicit GroupBox(const QString& title, QWidget* parent /TransferThis/ = nullptr);

    QString description() const;
    int descriptionHeight(int width) const;

public slots:
    void setDescription(const QString& description);

signals:
    void descriptionChanged();

protected:
    virtual void changeEvent(QEvent* e);
    virtual void resizeEvent(QResizeEvent* e);
    virtual void showEvent(QShowEvent* e);
};

};
};
