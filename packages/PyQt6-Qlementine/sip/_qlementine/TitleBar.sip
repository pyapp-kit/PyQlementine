namespace oclero
{
namespace qlementine
{

enum class TitleBarStyle
{
    Qlementine,
    Adwaita,
};

enum class CaptionButton
{
    Close,
    Minimize,
    Maximize,
    Menu,
};

struct CaptionButtonLayout
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/TitleBar.hpp>
%End

    QList<oclero::qlementine::CaptionButton> left;
    QList<oclero::qlementine::CaptionButton> right;
};

class TitleBar : QWidget
{

%TypeHeaderCode
#include <oclero/qlementine/widgets/TitleBar.hpp>
%End

public:
    explicit TitleBar(QWidget* parent /TransferThis/ = nullptr);
    virtual ~TitleBar();

    QString title() const;

    QWidget* contentWidget() const;
    void setContentWidget(QWidget* widget /Transfer/);

    TitleBarStyle titleBarStyle() const;
    bool captionButtonsVisible() const;
    CaptionButtonLayout captionButtonLayout() const;

    int leftInset() const;
    int rightInset() const;
    void setSystemInsets(int left, int right);

    int leadingWidth() const;
    void setLeadingWidth(int width);

    bool contentAfterLeading() const;
    void setContentAfterLeading(bool after);

    void setHitTestVisible(QWidget* widget, bool visible);
    bool isDragArea(const QPoint& pos) const;

    std::optional<oclero::qlementine::CaptionButton> captionButtonAt(const QPoint& pos) const;
    QRect captionButtonRect(CaptionButton button) const;

    void setHoveredCaptionButton(std::optional<oclero::qlementine::CaptionButton> button);
    void setPressedCaptionButton(std::optional<oclero::qlementine::CaptionButton> button);

    QSize minimumSizeHint() const;
    QSize sizeHint() const;

public slots:
    void setTitle(const QString& title);
    void setTitleBarStyle(TitleBarStyle style);
    void setCaptionButtonsVisible(bool visible);
    void setCaptionButtonLayout(const CaptionButtonLayout& layout);

signals:
    void titleChanged();
    void captionButtonsVisibleChanged();
    void closeRequested();
    void minimizeRequested();
    void maximizeRequested();
    void menuRequested(const QPoint& globalPos);
    void moveRequested();
    void doubleClicked();

protected:
    virtual bool event(QEvent* evt);
    virtual void paintEvent(QPaintEvent* evt);
    virtual void resizeEvent(QResizeEvent* evt);
    virtual void mousePressEvent(QMouseEvent* evt);
    virtual void mouseMoveEvent(QMouseEvent* evt);
    virtual void mouseReleaseEvent(QMouseEvent* evt);
    virtual void mouseDoubleClickEvent(QMouseEvent* evt);
    virtual void leaveEvent(QEvent* evt);
};

};
};

%MappedType QList<oclero::qlementine::CaptionButton>
        /TypeHintIn="Iterable[CaptionButton]", TypeHintOut="List[CaptionButton]",
        TypeHintValue="[]"/
{
%TypeHeaderCode
#include <oclero/qlementine/widgets/TitleBar.hpp>
%End

%ConvertFromTypeCode
    PyObject* l = PyList_New(sipCpp->size());
    if (!l)
        return 0;

    for (int i = 0; i < sipCpp->size(); ++i) {
        PyObject* eobj = sipConvertFromEnum(static_cast<int>(sipCpp->at(i)), sipType_oclero_qlementine_CaptionButton);
        if (!eobj) {
            Py_DECREF(l);
            return 0;
        }
        PyList_SetItem(l, i, eobj);
    }

    return l;
%End

%ConvertToTypeCode
    PyObject* iter = PyObject_GetIter(sipPy);

    if (!sipIsErr) {
        PyErr_Clear();
        Py_XDECREF(iter);
        return (iter && !PyBytes_Check(sipPy) && !PyUnicode_Check(sipPy));
    }

    if (!iter) {
        *sipIsErr = 1;
        return 0;
    }

    auto* ql = new QList<oclero::qlementine::CaptionButton>;

    for (Py_ssize_t i = 0;; ++i) {
        PyErr_Clear();
        PyObject* itm = PyIter_Next(iter);

        if (!itm) {
            if (PyErr_Occurred()) {
                delete ql;
                Py_DECREF(iter);
                *sipIsErr = 1;
                return 0;
            }
            break;
        }

        int v = sipConvertToEnum(itm, sipType_oclero_qlementine_CaptionButton);

        if (PyErr_Occurred()) {
            PyErr_Format(PyExc_TypeError, "index %zd has type '%s' but 'CaptionButton' is expected", i,
                sipPyTypeName(Py_TYPE(itm)));
            Py_DECREF(itm);
            delete ql;
            Py_DECREF(iter);
            *sipIsErr = 1;
            return 0;
        }

        ql->append(static_cast<oclero::qlementine::CaptionButton>(v));
        Py_DECREF(itm);
    }

    Py_DECREF(iter);

    *sipCppPtr = ql;
    return sipGetState(sipTransferObj);
%End
};

%MappedType std::optional<oclero::qlementine::CaptionButton>
        /AllowNone, TypeHint="Optional[CaptionButton]", TypeHintValue="None"/
{
%TypeHeaderCode
#include <optional>
#include <oclero/qlementine/widgets/TitleBar.hpp>
%End

%ConvertFromTypeCode
    if (!sipCpp->has_value()) {
        Py_INCREF(Py_None);
        return Py_None;
    }
    return sipConvertFromEnum(static_cast<int>(sipCpp->value()), sipType_oclero_qlementine_CaptionButton);
%End

%ConvertToTypeCode
    if (!sipIsErr)
        return sipPy == Py_None || PyObject_IsInstance(sipPy,
            (PyObject*)sipTypeAsPyTypeObject(sipType_oclero_qlementine_CaptionButton)) == 1;

    if (sipPy == Py_None) {
        *sipCppPtr = new std::optional<oclero::qlementine::CaptionButton>();
    } else {
        int v = sipConvertToEnum(sipPy, sipType_oclero_qlementine_CaptionButton);
        *sipCppPtr = new std::optional<oclero::qlementine::CaptionButton>(static_cast<oclero::qlementine::CaptionButton>(v));
    }
    return sipGetState(sipTransferObj);
%End
};
