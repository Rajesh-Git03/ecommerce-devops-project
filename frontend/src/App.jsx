
import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [products, setProducts] = useState([]);
  const [cart, setCart] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("/api/products")
      .then((response) => {
        if (!response.ok) throw new Error("Failed to load products");
        return response.json();
      })
      .then((data) => setProducts(data))
      .catch(() => setError("Unable to connect to the backend API."))
      .finally(() => setLoading(false));
  }, []);

  const addToCart = (product) => {
    setCart((current) => [...current, product]);
  };

  const total = cart.reduce((sum, item) => sum + item.price, 0);

  return (
    <div className="app">
      <header className="navbar">
        <h1>ShopZone</h1>
        <div className="cart">🛒 Cart ({cart.length})</div>
      </header>

      <section className="hero">
        <h2>Welcome to ShopZone</h2>
        <p>Discover great products at great prices.</p>
      </section>

      <main className="container">
        <h2>Our Products</h2>

        {loading && <p>Loading products...</p>}
        {error && <p className="error">{error}</p>}

        <div className="products">
          {products.map((product) => (
            <div className="product-card" key={product.id}>
              <div className="product-icon">📦</div>
              <h3>{product.name}</h3>
              <p>{product.description}</p>
              <h3>₹{product.price.toLocaleString("en-IN")}</h3>
              <button onClick={() => addToCart(product)}>
                Add to Cart
              </button>
            </div>
          ))}
        </div>

        <section className="cart-summary">
          <h2>Shopping Cart</h2>
          <p>Items: {cart.length}</p>
          <h3>Total: ₹{total.toLocaleString("en-IN")}</h3>
          {cart.length > 0 && (
            <button onClick={() => setCart([])}>Clear Cart</button>
          )}
        </section>
      </main>

      <footer>
        <p>ShopZone | Powered by React, Flask and PostgreSQL</p>
      </footer>
    </div>
  );
}

export default App;
