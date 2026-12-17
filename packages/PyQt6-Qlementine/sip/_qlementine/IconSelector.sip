namespace oclero
{
namespace qlementine
{

class IconSelector : PopoverButton
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/IconSelector.hpp>
%End

public:
    explicit IconSelector(QWidget* parent /TransferThis/ = nullptr);

    const QString& iconPath() const;
    const QString& iconDirectory() const;
    QString searchPlaceholderText() const;

    QSize sizeHint() const;

public slots:
    void setIconPath(const QString& iconPath);
    void setIconDirectory(const QString& iconDirectory);
    void setSearchPlaceholderText(const QString& text);

signals:
    void iconPathChanged(const QString& iconPath);
    void iconDirectoryChanged();
    void searchPlaceholderTextChanged();
};

};
};
