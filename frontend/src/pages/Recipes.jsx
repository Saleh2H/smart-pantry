import { useEffect, useState } from "react";

import { apiRequest } from "../api/client.js";

const emptyRecipeForm = {
  title: "",
  description: "",
  instructions: "",
  prep_time_minutes: "",
  ingredientsText: "",
};

function parseIngredients(text) {
  return text
    .split("\n")
    .map((line) => line.trim())
    .filter(Boolean)
    .map((line) => {
      const [name, quantity, unit] = line.split(",").map((part) => part.trim());
      return {
        name,
        quantity_required: Number(quantity),
        unit,
      };
    })
    .filter((ingredient) => ingredient.name && ingredient.quantity_required && ingredient.unit);
}

function Recipes() {
  const [recipes, setRecipes] = useState([]);
  const [formData, setFormData] = useState(emptyRecipeForm);
  const [message, setMessage] = useState("");
  const [isError, setIsError] = useState(false);
  const [isLoading, setIsLoading] = useState(true);

  async function loadRecipes() {
    try {
      setIsLoading(true);
      const data = await apiRequest("/recipes");
      setRecipes(data);
      setMessage("");
      setIsError(false);
    } catch {
      setIsError(true);
      setMessage("بارگذاری دستور غذاها ناموفق بود.");
    } finally {
      setIsLoading(false);
    }
  }

  useEffect(() => {
    loadRecipes();
  }, []);

  function handleChange(event) {
    const { name, value } = event.target;
    setFormData((current) => ({ ...current, [name]: value }));
  }

  async function handleSubmit(event) {
    event.preventDefault();
    const ingredients = parseIngredients(formData.ingredientsText);

    if (ingredients.length === 0) {
      setIsError(true);
      setMessage("حداقل یک ماده اولیه وارد کنید.");
      return;
    }

    try {
      await apiRequest("/recipes", {
        method: "POST",
        body: JSON.stringify({
          title: formData.title,
          description: formData.description,
          instructions: formData.instructions,
          prep_time_minutes: Number(formData.prep_time_minutes),
          ingredients,
        }),
      });
      setFormData(emptyRecipeForm);
      setIsError(false);
      setMessage("دستور غذای جدید اضافه شد.");
      await loadRecipes();
    } catch {
      setIsError(true);
      setMessage("افزودن دستور غذا ناموفق بود.");
    }
  }

  async function deleteRecipe(recipeId) {
    try {
      await apiRequest(`/recipes/${recipeId}`, { method: "DELETE" });
      setIsError(false);
      setMessage("دستور غذا حذف شد.");
      await loadRecipes();
    } catch {
      setIsError(true);
      setMessage("حذف دستور غذا ناموفق بود.");
    }
  }

  return (
    <section className="page-section">
      <h1>دستور غذاها</h1>
      <p>دستورهای پیش‌فرض و دستورهای شخصی خود را ببینید.</p>

      {message && <p className={isError ? "message error" : "message success"}>{message}</p>}

      <form className="form-card" onSubmit={handleSubmit}>
        <label htmlFor="title">عنوان دستور غذا</label>
        <input id="title" name="title" value={formData.title} onChange={handleChange} required />

        <label htmlFor="description">توضیح کوتاه</label>
        <input
          id="description"
          name="description"
          value={formData.description}
          onChange={handleChange}
          required
        />

        <label htmlFor="instructions">روش تهیه</label>
        <textarea
          id="instructions"
          name="instructions"
          value={formData.instructions}
          onChange={handleChange}
          required
        />

        <label htmlFor="prep_time_minutes">زمان آماده‌سازی به دقیقه</label>
        <input
          id="prep_time_minutes"
          name="prep_time_minutes"
          type="number"
          min="1"
          value={formData.prep_time_minutes}
          onChange={handleChange}
          required
        />

        <label htmlFor="ingredientsText">مواد اولیه</label>
        <textarea
          id="ingredientsText"
          name="ingredientsText"
          value={formData.ingredientsText}
          onChange={handleChange}
          placeholder={"هر خط: نام, مقدار, واحد\nمثال: egg, 2, piece"}
          required
        />

        <button type="submit">افزودن دستور غذا</button>
      </form>

      <h2>لیست دستور غذاها</h2>
      {isLoading ? (
        <p>در حال بارگذاری...</p>
      ) : (
        <div className="item-list">
          {recipes.map((recipe) => (
            <article className="list-item recipe-item" key={recipe.id}>
              <div>
                <strong>{recipe.title}</strong>
                <span>{recipe.description}</span>
                <span>زمان آماده‌سازی: {recipe.prep_time_minutes} دقیقه</span>
                <span>{recipe.user_id === null ? "دستور پیش‌فرض" : "دستور شخصی"}</span>
                <ul>
                  {recipe.ingredients.map((ingredient) => (
                    <li key={ingredient.id}>
                      {ingredient.name}: {ingredient.quantity_required} {ingredient.unit}
                    </li>
                  ))}
                </ul>
              </div>
              {recipe.user_id !== null && (
                <button className="danger-button" type="button" onClick={() => deleteRecipe(recipe.id)}>
                  حذف
                </button>
              )}
            </article>
          ))}
        </div>
      )}
    </section>
  );
}

export default Recipes;
