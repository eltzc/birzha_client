<!-- src/views/AboutView.vue -->
<template>
  <div class="about-container">
    <section class="about-section">
      <h2>О нас</h2>
      <p>Мечтаете реализовать свою идею, но не знаете, с чего начать? "Мечта" – это место, где ваши мечты становятся реальностью. Мы объединяем предпринимателей, инвесторов и профессионалов, создавая благоприятную среду для рождения и развития новых проектов. Разместите свое предложение на нашей бирже и найдите все необходимые ресурсы для его воплощения.</p>
    </section>

    <section class="mission-section">
      <h2>Наша миссия</h2>
      <p>Гарантировать высокое качество предоставляемых услуг, обеспечивая безопасность и надежность для всех участников биржи.</p>
    </section>

    <section class="values-section" >
      <h2>Наши ценности</h2>
      <p>Наша компания создана для того, чтобы соединить талантливых фрилансеров с клиентами, нуждающимися в качественных услугах. Мы стремимся к созданию прозрачной и безопасной среды для сотрудничества.</p>
      <ul style="padding: 0 20px;">
        <li>Качество</li>
        <li>Надежность</li>
        <li>Профессионализм</li>
        <li>Клиентоориентированность</li>
      </ul>
    </section>

    <section class="team-section">
      <h2>Наша команда</h2>
      <div class="team-grid">
        <div class="team-member" v-for="(member, index) in teamMembers" :key="index">
          <div class="member-card">
            <div class="member-image">
              <img :src="member.image" :alt="member.name">
            </div>
            <h3 style="text-align: center;">{{ member.name }}</h3>
            <p>{{ member.position }}</p>
            <p class="member-description">{{ member.description }}</p>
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
      teamMembers: [
        {
          name: "Воронин Леонид",
          position: "Генеральный директор",
          description: "Ответственен за общее стратегическое руководство и развитие компании. Обладает более чем 10-летним опытом в сфере IT и управления проектами.",
          image: "/Images/director.jpg"
        },
        {
          name: "Сидоров Константин",
          position: "QA-инженер",
          description: "Отвечает за тестирование и контроль качества платформы, обеспечивает бесперебойную работу и отсутствие ошибок. Внимателен к деталям и обладает аналитическим складом ума.",
          image: "/Images/injener.jpg"
        },
        {
          name: "Иванов Алексей",
          position: "Руководитель отдела маркетинга",
          description: "Разрабатывает и реализует маркетинговую стратегию, продвигает платформу на рынке. Специалист по digital-маркетингу с опытом работы в крупных компаниях.",
          image: "/Images/rukovoditel_OM.jpg"
        },
        {
          name: "Середов Иван",
          position: "Руководитель отдела поддержки",
          description: "Организует работу отдела, отвечает за своевременное и качественное решение вопросов пользователей. Ориентирован на клиента и обладает высоким уровнем эмпатии.",
          image: "/Images/rukovoditel_OP.jpg"
        }
      ]
    };
  }
};
</script>

<style scoped>
.about-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 3rem 20px;
}

.about-section, .mission-section, .values-section {
  margin-bottom: 3.5rem;
  padding: 2.5rem;
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 5px 20px rgba(0, 0, 0, 0.08);
  transition: transform 0.3s ease;
}

.about-section:hover, .mission-section:hover, .values-section:hover {
  transform: translateY(-5px);
}

.team-section {
  margin-top: 2rem;
}

.team-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 2rem;
  margin-top: 2rem;
}

.member-card {
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 5px 20px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  overflow: hidden;
}

.member-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 15px 30px rgba(0, 0, 0, 0.15);
}

.member-image {
  position: relative;
  height: 250px;
  overflow: hidden;
}

.member-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}

.overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.3s ease;
  flex-direction: column;
}

.member-card:hover .overlay {
  opacity: 1;
}

.social-icons {
  display: flex;
  gap: 1rem;
}

.social-icons a {
  color: white;
  font-size: 1.2rem;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: #4facfe;
  transition: all 0.3s ease;
}

.social-icons a:hover {
  transform: scale(1.2);
  background: #00f2fe;
}

.member-card h3 {
  font-size: 1.4rem;
  margin: 1.5rem 0 0.5rem;
  color: #2c3e50;
}

.member-card p {
  padding: 0 1.5rem;
  margin-bottom: 1rem;
}

.member-description {
  color: #666;
  line-height: 1.6;
  overflow: hidden;
}

ul {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 1rem;
  margin-top: 1.5rem;
  padding: 0;
}

ul li {
  padding: 10px 0;
  font-weight: bold;
  position: relative;
}

@media (max-width: 768px) {
  .about-container {
    padding: 2rem 15px;
  }
  
  .about-section, .mission-section, .values-section {
    padding: 2rem 1.5rem;
  }
}
</style>