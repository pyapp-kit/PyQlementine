namespace oclero
{
namespace qlementine
{

class NavigationView : QWidget
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/NavigationView.hpp>
%End

public:
    explicit NavigationView(QWidget* parent /TransferThis/ = nullptr);

    NavigationSidebar* sidebar() const;
    QStackedWidget* stackedWidget() const;

    int addPage(QWidget* page /Transfer/, const QString& text, const QIcon& icon = QIcon(), const QString& badge = QString());
    int addBottomPage(QWidget* page /Transfer/, const QString& text, const QIcon& icon = QIcon(), const QString& badge = QString());
    int addChildPage(int parentIndex, QWidget* page /Transfer/, const QString& text, const QIcon& icon = QIcon(),
        const QString& badge = QString());
    void removePage(int index);

    QWidget* page(int index) const;
    QWidget* currentPage() const;

    int currentIndex() const;
    int autoCompactWidth() const;

    QWidget* contentFooterWidget() const;
    void setContentFooterWidget(QWidget* widget /Transfer/);

public slots:
    void setCurrentIndex(int index);
    void setAutoCompactWidth(int width);

signals:
    void currentIndexChanged();
    void autoCompactWidthChanged();
    void contentFooterWidgetChanged();

protected:
    virtual void resizeEvent(QResizeEvent* e);
    virtual void showEvent(QShowEvent* e);
    virtual bool eventFilter(QObject* watched, QEvent* e);
};

};
};
