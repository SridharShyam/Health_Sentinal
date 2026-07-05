import axios from 'axios';

const API_URL = 'http://localhost:8000/api/v1';

export const api = {
  assessPatient: async (patientData) => {
    const response = await axios.post(`${API_URL}/assess`, patientData);
    return response.data;
  },
  
  recommendDiet: async (patientId, region, mealType) => {
    const response = await axios.post(`${API_URL}/recommend-diet`, {
      patient_id: patientId,
      region: region,
      meal_type: mealType
    });
    return response.data;
  },
  
  getDailyPlan: async (patientId, region) => {
    const response = await axios.post(`${API_URL}/daily-plan`, {
      patient_id: patientId,
      region: region
    });
    return response.data;
  },
  
  getModelPerformance: async () => {
    const response = await axios.get(`${API_URL}/model-performance`);
    return response.data;
  },
  
  chatWithAI: async (message, patientContext) => {
    const response = await axios.post(`${API_URL}/chat`, {
      message: message,
      patient_context: patientContext
    });
    return response.data;
  }
};
