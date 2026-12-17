namespace oclero
{
namespace qlementine
{

class NavigationSidebar : NavigationBar
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/NavigationSidebar.hpp>
%End

public:
    explicit NavigationSidebar(QWidget* parent /TransferThis/ = nullptr);

    QSize sizeHint() const;

    int addBottomItem(const QString& text, const QIcon& icon = QIcon(), const QString& badge = QString(), const QVariant& itemData = QVariant());
    int addChildItem(int parentIndex, const QString& text, const QIcon& icon = QIcon(), const QString& badge = QString(),
        const QVariant& itemData = QVariant());
    int addSection(const QString& title);
    int addSeparator();
    int addBottomSeparator();
    virtual void removeItem(int index);

    bool isItemExpanded(int index) const;
    bool compact() const;
    int expandedWidth() const;

    QWidget* headerWidget() const;
    void setHeaderWidget(QWidget* widget /Transfer/);

    QWidget* footerWidget() const;
    void setFooterWidget(QWidget* widget /Transfer/);

public slots:
    void setItemExpanded(int index, bool expanded);
    void setCompact(bool compact);
    void toggleCompact();
    void setExpandedWidth(int width);

signals:
    void compactChanged();
    void expandedWidthChanged();
    void headerWidgetChanged();
    void footerWidgetChanged();
    void itemExpandedChanged(int index);
    void itemAboutToBeRemoved(int index);

protected:
    virtual int itemAtPos(const QPoint& pos) const;
    virtual bool canSelectItem(int index) const;

    virtual void keyPressEvent(QKeyEvent* e);
    virtual void mouseReleaseEvent(QMouseEvent* e);
    virtual void wheelEvent(QWheelEvent* e);
    virtual void paintEvent(QPaintEvent* e);
    virtual bool event(QEvent* e);
};

};
};
