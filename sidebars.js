// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  // By default, Docusaurus generates a sidebar from the docs folder structure
  tutorialSidebar: [
    {
      type: 'category',
      label: 'Module 1: ROS 2 Foundations',
      items: [
        'ros2-foundations/intro',
        'ros2-foundations/concepts',
        'ros2-foundations/pipelines',
        'ros2-foundations/actions',
        'ros2-foundations/architecture',
      ],
    },
    {
      type: 'category',
      label: 'Module 2: Digital Twin Simulation',
      items: [
        'digital-twin-simulation/intro-to-digital-twins',
        'digital-twin-simulation/building-urdf-xacro',
        'digital-twin-simulation/gazebo-basics',
        'digital-twin-simulation/unity-robotics-hub',
        'digital-twin-simulation/full-digital-twin',
      ],
    },
    {
      type: 'category',
      label: 'Module 3: The AI Robot Brain (NVIDIA)',
      items: [
        'ai-robot-brain-nvidia/intro-to-isaac',
        'ai-robot-brain-nvidia/perception-pipelines',
        'ai-robot-brain-nvidia/motion-planning',
        'ai-robot-brain-nvidia/reinforcement-learning',
        'ai-robot-brain-nvidia/isaac-ros-bridge',
      ],
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action (VLA)',
      items: [
        'vla-interaction/intro-to-vla',
        'vla-interaction/vla-perception',
        'vla-interaction/vla-planning',
        'vla-interaction/vla-acting',
        'vla-interaction/e2e-vla-pipeline',
      ],
    },
  ],

};

module.exports = sidebars;
