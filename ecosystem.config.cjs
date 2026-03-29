module.exports = {
  apps: [
    {
      name: 'atlm-server',
      script: 'python3',
      args: 'app.py',
      cwd: '/home/user/webapp/backend',
      env: {
        FLASK_PORT: 3000,
        FLASK_DEBUG: 'false',
      },
      watch: false,
      instances: 1,
      exec_mode: 'fork',
    }
  ]
}
