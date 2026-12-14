namespace oclero
{
namespace qlementine
{

class UnifiedWindow : QWidget
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/UnifiedWindow.hpp>
%End

public:
    explicit UnifiedWindow(QWidget* parent /TransferThis/ = nullptr);
    virtual ~UnifiedWindow();

    TitleBar* titleBar() const;

    QWidget* centralWidget() const;
    void setCentralWidget(QWidget* widget /Transfer/);

    int contentCornerRadius() const;
    void setContentCornerRadius(int radius);

    Qt::Edges contentInsetEdges() const;
    void setContentInsetEdges(Qt::Edges edges);

    QStatusBar* statusBar() const;
    void setStatusBar(QStatusBar* statusBar /Transfer/);

    QWidget* leadingWidget() const;
    void setLeadingWidget(QWidget* widget /Transfer/);

protected:
    virtual bool event(QEvent* evt);
    virtual void paintEvent(QPaintEvent* evt);
};

};
};
