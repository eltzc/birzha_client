<!-- src/components/Footer.vue -->
<template>
  <footer>
    <div class="footer-content">
      <p class="great-vibes-regular">&copy; Биржа Услуг "Мечта" 2025</p>
    </div>
  </footer>
</template>

<style scoped>
.great-vibes-regular {
  font-family: "Great Vibes", cursive;
  font-weight: 400;
  font-style: normal;
  font-size: 1.8rem;
  margin-bottom: 0.5rem;
}

footer {
  background: linear-gradient(to right, #2c3e50, #1a2530);
  color: #fff;
  text-align: center;
  padding: 2rem 0;
  /* margin-top: 3rem; */
  box-shadow: 0 -4px 15px rgba(0, 0, 0, 0.3);
  position: relative;
}

.footer-content {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1rem;
}

.social-links {
  display: flex;
  gap: 1.5rem;
  margin-top: 0.5rem;
}

.social-links a {
  color: #fff;
  font-size: 1.2rem;
  transition: all 0.3s ease;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.1);
}

.social-links a:hover {
  transform: translateY(-3px);
  background: rgba(255, 255, 255, 0.2);
  color: #4facfe;
}

@media (max-width: 768px) {
  .footer-content {
    padding: 0 20px;
  }
  
  .social-links {
    gap: 1rem;
  }
}
</style>