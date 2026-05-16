import { useEffect, useState } from "react";

import { apiRequest } from "../api/client.js";

const emptyForm = {
  name: "",
  quantity: "",
  unit: "",
  expiry_date: "",
};

function Pantry() {
  const [items, setItems] = useState([]);
  const [expiringItems, setExpiringItems] = useState([]);
  const [formData, setFormData] = useState(emptyForm);
  const [editingItemId, setEditingItemId] = useState(null);
  const [message, setMessage] = useState("");
  const [isError, setIsError] = useState(false);
  const [isLoading, setIsLoading] = useState(true);

  async function loadPantry() {
    try {
      setIsLoading(true);
      const [pantryData, expiringData] = await Promise.all([
        apiRequest("/pantry/items"),
        apiRequest("/pantry/expiring-soon?days=7"),
      ]);
      setItems(pantryData);
      setExpiringItems(expiringData);
      setIsError(false);
      setMessage("");
    } catch {
      setIsError(true);
      setMessage("بارگذاری انبار ناموفق بود.");
    } finally {
      setIsLoading(false);
    }
  }

  useEffect(() => {
    loadPantry();
  }, []);

  function handleChange(event) {
    const { name, value } = event.target;
    setFormData((current) => ({ ...current, [name]: value }));
  }

  function startEditing(item) {
    setEditingItemId(item.id);
    setFormData({
      name: item.name,
      quantity: String(item.quantity),
      unit: item.unit,
      expiry_date: item.expiry_date || "",
    });
  }

  function resetForm() {
    setEditingItemId(null);
    setFormData(emptyForm);
  }

  async function handleSubmit(event) {
    event.preventDefault();
    const payload = {
      name: formData.name,
      quantity: Number(formData.quantity),
      unit: formData.unit,
      expiry_date: formData.expiry_date || null,
    };

    try {
      if (editingItemId) {
        await apiRequest(`/pantry/items/${editingItemId}`, {
          method: "PATCH",
          body: JSON.stringify(payload),
        });
        setMessage("آیتم انبار با موفقیت ویرایش شد.");
      } else {
        await apiRequest("/pantry/items", {
          method: "POST",
          body: JSON.stringify(payload),
        });
        setMessage("آیتم جدید به انبار اضافه شد.");
      }
      setIsError(false);
      resetForm();
      await loadPantry();
    } catch {
      setIsError(true);
      setMessage("ذخیره آیتم ناموفق بود.");
    }
  }

  async function deleteItem(itemId) {
    try {
      await apiRequest(`/pantry/items/${itemId}`, { method: "DELETE" });
      setIsError(false);
      setMessage("آیتم از انبار حذف شد.");
      await loadPantry();
    } catch {
      setIsError(true);
      setMessage("حذف آیتم ناموفق بود.");
    }
  }

  return (
    <section className="page-section">
      <h1>انبار</h1>
      <p>مواد غذایی موجود در خانه را مدیریت کنید.</p>

      {message && <p className={isError ? "message error" : "message success"}>{message}</p>}

      <form className="form-card form-grid" onSubmit={handleSubmit}>
        <label htmlFor="name">نام ماده غذایی</label>
        <input id="name" name="name" value={formData.name} onChange={handleChange} required />

        <label htmlFor="quantity">مقدار</label>
        <input
          id="quantity"
          name="quantity"
          type="number"
          step="0.01"
          value={formData.quantity}
          onChange={handleChange}
          required
        />

        <label htmlFor="unit">واحد</label>
        <input id="unit" name="unit" value={formData.unit} onChange={handleChange} required />

        <label htmlFor="expiry_date">تاریخ انقضا</label>
        <input
          id="expiry_date"
          name="expiry_date"
          type="date"
          value={formData.expiry_date}
          onChange={handleChange}
        />

        <div className="button-row">
          <button type="submit">{editingItemId ? "ذخیره ویرایش" : "افزودن آیتم"}</button>
          {editingItemId && (
            <button className="secondary-button" type="button" onClick={resetForm}>
              لغو
            </button>
          )}
        </div>
      </form>

      <div className="content-grid">
        <div>
          <h2>مواد موجود</h2>
          {isLoading ? (
            <p>در حال بارگذاری...</p>
          ) : items.length === 0 ? (
            <p>هنوز آیتمی در انبار ثبت نشده است.</p>
          ) : (
            <div className="item-list">
              {items.map((item) => (
                <article className="list-item" key={item.id}>
                  <div>
                    <strong>{item.name}</strong>
                    <span>
                      {item.quantity} {item.unit}
                    </span>
                    {item.expiry_date && <span>انقضا: {item.expiry_date}</span>}
                  </div>
                  <div className="button-row">
                    <button className="secondary-button" type="button" onClick={() => startEditing(item)}>
                      ویرایش
                    </button>
                    <button className="danger-button" type="button" onClick={() => deleteItem(item.id)}>
                      حذف
                    </button>
                  </div>
                </article>
              ))}
            </div>
          )}
        </div>

        <div>
          <h2>نزدیک به انقضا</h2>
          {expiringItems.length === 0 ? (
            <p>موردی برای ۷ روز آینده پیدا نشد.</p>
          ) : (
            <div className="item-list">
              {expiringItems.map((item) => (
                <article className="list-item" key={item.id}>
                  <strong>{item.name}</strong>
                  <span>{item.expiry_date}</span>
                </article>
              ))}
            </div>
          )}
        </div>
      </div>
    </section>
  );
}

export default Pantry;
