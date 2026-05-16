import { Link } from "react-router-dom";

function Dashboard() {
  return (
    <section className="page-section">
      <h1>داشبورد</h1>
      <p>خوش آمدید. از اینجا می‌توانید انبار، دستور غذاها و پیشنهادهای غذایی خود را مدیریت کنید.</p>

      <div className="summary-grid">
        <Link className="summary-card" to="/pantry">
          <h2>انبار</h2>
          <p>مواد غذایی موجود در خانه را اضافه، ویرایش و حذف کنید.</p>
        </Link>
        <Link className="summary-card" to="/recipes">
          <h2>دستور غذاها</h2>
          <p>دستورهای پیش‌فرض را ببینید و دستور شخصی خود را اضافه کنید.</p>
        </Link>
        <Link className="summary-card" to="/matches">
          <h2>پیشنهاد غذا</h2>
          <p>ببینید با مواد موجود چه غذاهایی قابل پخت هستند.</p>
        </Link>
      </div>
    </section>
  );
}

export default Dashboard;
