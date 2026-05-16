import { useEffect, useState } from "react";

import { apiRequest } from "../api/client.js";

function Matches() {
  const [matches, setMatches] = useState([]);
  const [onlyCookable, setOnlyCookable] = useState(false);
  const [minMatch, setMinMatch] = useState(0);
  const [message, setMessage] = useState("");
  const [isLoading, setIsLoading] = useState(true);

  async function loadMatches() {
    try {
      setIsLoading(true);
      const params = new URLSearchParams({
        only_cookable: String(onlyCookable),
        min_match: String(minMatch || 0),
      });
      const data = await apiRequest(`/recipes/match?${params.toString()}`);
      setMatches(data);
      setMessage("");
    } catch {
      setMessage("بارگذاری پیشنهادهای غذا ناموفق بود.");
    } finally {
      setIsLoading(false);
    }
  }

  useEffect(() => {
    loadMatches();
  }, []);

  function handleSubmit(event) {
    event.preventDefault();
    loadMatches();
  }

  return (
    <section className="page-section">
      <h1>پیشنهادهای غذا</h1>
      <p>دستور غذاها بر اساس مواد موجود در انبار شما بررسی می‌شوند.</p>

      <form className="filter-bar" onSubmit={handleSubmit}>
        <label className="checkbox-label">
          <input
            type="checkbox"
            checked={onlyCookable}
            onChange={(event) => setOnlyCookable(event.target.checked)}
          />
          فقط قابل پخت
        </label>

        <label htmlFor="minMatch">حداقل درصد تطابق</label>
        <input
          id="minMatch"
          type="number"
          min="0"
          max="100"
          value={minMatch}
          onChange={(event) => setMinMatch(event.target.value)}
        />

        <button type="submit">اعمال فیلتر</button>
      </form>

      {message && <p className="message error">{message}</p>}

      {isLoading ? (
        <p>در حال بارگذاری...</p>
      ) : matches.length === 0 ? (
        <p>پیشنهادی با این فیلترها پیدا نشد.</p>
      ) : (
        <div className="item-list">
          {matches.map((match) => (
            <article className="list-item recipe-item" key={match.recipe_id}>
              <div>
                <strong>{match.title}</strong>
                <span>درصد تطابق: {match.match_percentage}%</span>
                <span>{match.can_cook ? "قابل پخت" : "نیاز به مواد بیشتر"}</span>

                <h3>مواد موجود</h3>
                {match.available_ingredients.length === 0 ? (
                  <p>موردی موجود نیست.</p>
                ) : (
                  <ul>
                    {match.available_ingredients.map((ingredient) => (
                      <li key={`${match.recipe_id}-${ingredient.name}-available`}>
                        {ingredient.name}: {ingredient.available} / {ingredient.required} {ingredient.unit}
                      </li>
                    ))}
                  </ul>
                )}

                <h3>مواد کمبود</h3>
                {match.missing_ingredients.length === 0 ? (
                  <p>کمبودی وجود ندارد.</p>
                ) : (
                  <ul>
                    {match.missing_ingredients.map((ingredient) => (
                      <li key={`${match.recipe_id}-${ingredient.name}-missing`}>
                        {ingredient.name}: {ingredient.available} / {ingredient.required} {ingredient.unit}
                      </li>
                    ))}
                  </ul>
                )}
              </div>
            </article>
          ))}
        </div>
      )}
    </section>
  );
}

export default Matches;
