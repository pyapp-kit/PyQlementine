namespace oclero
{
namespace qlementine
{

class Sheet : QDialog
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/Sheet.hpp>
%End

public:
    enum class Result
    {
        None,
        Primary,
        Secondary,
    };

    enum class Button
    {
        None,
        Primary,
        Secondary,
        Close,
    };

    explicit Sheet(QWidget* parent /TransferThis/ = nullptr);
    virtual ~Sheet();

    static Sheet::Result showMessage(QWidget* parent, const QString& title, const QString& message,
        const QString& primaryButtonText, const QString& closeButtonText = QString(),
        const QString& secondaryButtonText = QString(), Qt::TextFormat textFormat = Qt::AutoText) /ReleaseGIL/;

    QString title() const;

    QWidget* contentWidget() const;
    void setContentWidget(QWidget* widget /Transfer/);

    QString primaryButtonText() const;
    QString secondaryButtonText() const;
    QString closeButtonText() const;

    bool primaryButtonEnabled() const;
    bool secondaryButtonEnabled() const;

    bool primaryButtonClosesSheet() const;
    bool secondaryButtonClosesSheet() const;

    Sheet::Button defaultButton() const;
    bool overlayEnabled() const;
    bool contentMarginsEnabled() const;

public slots:
    void setTitle(const QString& title);
    void setPrimaryButtonText(const QString& text);
    void setSecondaryButtonText(const QString& text);
    void setCloseButtonText(const QString& text);
    void setPrimaryButtonEnabled(bool enabled);
    void setSecondaryButtonEnabled(bool enabled);
    void setPrimaryButtonClosesSheet(bool closes);
    void setSecondaryButtonClosesSheet(bool closes);
    void setDefaultButton(Sheet::Button button);
    void setOverlayEnabled(bool enabled);
    void setContentMarginsEnabled(bool enabled);

signals:
    void titleChanged();
    void contentWidgetChanged();
    void primaryButtonTextChanged();
    void secondaryButtonTextChanged();
    void closeButtonTextChanged();
    void primaryButtonEnabledChanged();
    void secondaryButtonEnabledChanged();
    void primaryButtonClosesSheetChanged();
    void secondaryButtonClosesSheetChanged();
    void defaultButtonChanged();
    void overlayEnabledChanged();
    void contentMarginsEnabledChanged();
    void primaryButtonClicked();
    void secondaryButtonClicked();
    void closeButtonClicked();

protected:
    virtual void showEvent(QShowEvent* evt);
    virtual void hideEvent(QHideEvent* evt);
    virtual void paintEvent(QPaintEvent* evt);
    virtual void resizeEvent(QResizeEvent* evt);
    virtual void changeEvent(QEvent* evt);
    virtual bool eventFilter(QObject* watched, QEvent* evt);
};

};
};
