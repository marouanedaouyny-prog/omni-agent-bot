import React, { useState } from 'react'

export const Settings: React.FC = () => {
  const [settings, setSettings] = useState({
    apiUrl: 'http://localhost:8000',
    autoRefresh: true,
    refreshInterval: 5000
  })

  const handleChange = (key: string, value: any) => {
    setSettings({ ...settings, [key]: value })
  }

  const handleSave = () => {
    localStorage.setItem('omniagent_settings', JSON.stringify(settings))
    alert('Settings saved!')
  }

  return (
    <div className="settings">
      <h2>Settings</h2>
      
      <div className="setting-item">
        <label>API URL</label>
        <input
          type="text"
          value={settings.apiUrl}
          onChange={(e) => handleChange('apiUrl', e.target.value)}
        />
      </div>

      <div className="setting-item">
        <label>
          <input
            type="checkbox"
            checked={settings.autoRefresh}
            onChange={(e) => handleChange('autoRefresh', e.target.checked)}
          />
          Auto Refresh
        </label>
      </div>

      <div className="setting-item">
        <label>Refresh Interval (ms)</label>
        <input
          type="number"
          value={settings.refreshInterval}
          onChange={(e) => handleChange('refreshInterval', parseInt(e.target.value))}
        />
      </div>

      <button onClick={handleSave}>Save Settings</button>
    </div>
  )
}
