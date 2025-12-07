import React from 'react';
import Layout from '@theme/Layout';

function Home() {
  return (
    <Layout title="Home" description="Humanoid Robotics: From Scratch">
      <header>
        <div className="container">
          <h1>Welcome to Humanoid Robotics: From Scratch</h1>
          <p>An open-source guide to building and programming humanoid robots.</p>
        </div>
      </header>
      <main>
        <section className="container">
          <h2>Get Started</h2>
          <p>Explore the book using the sidebar navigation. Learn about ROS 2, Digital Twins, AI brains, and VLA systems.</p>
          <p>This is a placeholder homepage. More content coming soon!</p>
        </section>
      </main>
    </Layout>
  );
}

export default Home;
