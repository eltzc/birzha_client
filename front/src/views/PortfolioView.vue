<!-- src/views/PortfolioView.vue -->
<template>
  <div class="portfolio-container">
    <h2>Наши проекты</h2>
    
    <section class="project-category">
      <h3>Интернет-магазины</h3>
      <div class="project-grid">
        <div class="project-card" v-for="(project, index) in eShops" :key="index">
          <div class="project-content">
            <img :src="project.image" :alt="project.title">
            <div class="project-info">
              <h4>{{ project.title }}</h4>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="project-category">
      <h3>Лендинги</h3>
      <div class="project-grid">
        <div class="project-card" v-for="(project, index) in landings" :key="index">
          <div class="project-content">
            <img :src="project.image" :alt="project.title">
            <div class="project-info">
              <h4>{{ project.title }}</h4>
            </div>
          </div>
        </div>
      </div>
    </section>
    
    <section class="project-category">
      <h3>Корпоративные сайты</h3>
      <div class="project-grid">
        <div class="project-card" v-for="(project, index) in corporate" :key="index">
          <div class="project-content">
            <img :src="project.image" :alt="project.title">
            <div class="project-info">
              <h4>{{ project.title }}</h4>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script>
export default {
  data() {
    return {
      eShops: [
        {
          title: "TechShop",
          description: "Верстка адаптивного интернет-магазина электроники",
          image: "/Images/techshop.png"
        },
        {
          title: "ColoShop",
          description: "Верстка интернет-магазина одежды с использованием CSS Grid",
          image: "/Images/coloshop.jpg"
        }
      ],
      landings: [
        {
          title: "Нетология",
          description: "Разработка лендинга для онлайн-школы",
          image: "/Images/netology.png"
        },
        {
          title: "Консалтинговые услуги",
          description: "Верстка лендинга для консалтинговой компании",
          image: "/Images/consulting.png"
        }
      ],
      corporate: [
        {
          title: "IT Solutions",
          description: "Многостраничный сайт для IT компании",
          image: "/Images/solution.jpg"
        },
        {
          title: "Eco Products",
          description: "Верстка сайта для компании, занимающейся экологичными продуктами",
          image: "/Images/products.png"
        }
      ]
    };
  }
};
</script>

<style scoped>
.portfolio-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 3rem 20px;
}

.project-category {
  margin-bottom: 3.5rem;
  background: #fff;
  padding: 2.5rem;
  border-radius: 12px;
  box-shadow: 0 5px 20px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
}

.project-category:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
}

.project-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 2rem;
  margin-top: 1.5rem;
}

.project-card {
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
}

.project-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 15px 30px rgba(0, 0, 0, 0.15);
}

.project-content {
  position: relative;
  height: 350px;
  overflow: hidden;
}

.project-content img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}

.project-info {
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  background: linear-gradient(to top, rgba(0,0,0,0.8), transparent);
  color: white;
  padding: 1.5rem;
  transform: translateY(100%);
  transition: transform 0.4s ease;
}

.project-card:hover .project-info {
  transform: translateY(0);
}

.project-card:hover .project-content img {
  transform: scale(1.1);
}

.project-info h4 {
  font-size: 1.4rem;
  margin-bottom: 0.5rem;
}

.project-info p {
  font-size: 0.95rem;
  opacity: 0.9;
}

@media (max-width: 768px) {
  .portfolio-container {
    padding: 2rem 15px;
  }
  
  .project-category {
    padding: 2rem 1.5rem;
  }
  
  .project-content {
    height: 280px;
  }
}
</style>