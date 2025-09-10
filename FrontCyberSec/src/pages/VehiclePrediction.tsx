import { useState } from "react";
import { useToast } from "@/components/ui/use-toast";
import { Loader2 } from "lucide-react";
import { fetchFromAPI } from "@/utils/apiClient";
import { ENDPOINTS } from "@/config/api";

interface VehicleFormData {
  rpm_mot: string;
  vitesse: string;
  post_acc: string;
  temp_moteur: string;
  diesl: string;
  angle_dir: string;
  frein: string;
  post_vitesse: string;
}

const VehiclePrediction = () => {
  const { toast } = useToast();
  const [isLoading, setIsLoading] = useState(false);
  const [formData, setFormData] = useState<VehicleFormData>({
    rpm_mot: "",
    vitesse: "",
    post_acc: "",
    temp_moteur: "",
    diesl: "",
    angle_dir: "",
    frein: "",
    post_vitesse: "",
  });

  const predictionLabels = [
    "0 (Regular)",
    "1 (Gear Attack)",
    "2 (Fuzzy)",
    "3 (DoS)",
    "4 (RPM)",
  ];

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);

    try {
      // Convert the form data to match Flask's expected format
      const formDataForFlask = new FormData();
      Object.entries(formData).forEach(([key, value]) => {
        formDataForFlask.append(key, value);
      });

      const response = await fetch(ENDPOINTS.VEHICLE_PREDICT, {
        method: "POST",
        body: formDataForFlask,
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      const result = data.prediction;
      const resultLabel =
        predictionLabels[result] ?? `${result} (Unknown)`; // Default label for unexpected responses

      toast({
        title: "Prediction Complete",
        description: `Vehicle Prediction Result: ${resultLabel}`,
      });
    } catch (error) {
      toast({
        variant: "destructive",
        title: "Error",
        description: "Failed to get prediction. Please try again.",
      });
      console.error("API request failed:", error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen pt-24 pb-12 bg-gradient-to-br from-primary/5 to-secondary/5">
      <div className="container max-w-2xl mx-auto px-4">
        <div className="bg-white rounded-xl shadow-sm border p-8 animate-fade-in">
          <h1 className="text-3xl font-bold text-gray-900 mb-6">
            Vehicle Data Prediction
          </h1>
          <p className="text-gray-600 mb-8">
            Enter the vehicle data points below to get predictions about vehicle
            behavior.
          </p>

          <form onSubmit={handleSubmit} className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  RPM Motor
                </label>
                <input
                  type="number"
                  name="rpm_mot"
                  value={formData.rpm_mot}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">Speed</label>
                <input
                  type="number"
                  name="vitesse"
                  value={formData.vitesse}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  Post Acceleration
                </label>
                <input
                  type="number"
                  name="post_acc"
                  value={formData.post_acc}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  Engine Temperature
                </label>
                <input
                  type="number"
                  name="temp_moteur"
                  value={formData.temp_moteur}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  Diesel Level
                </label>
                <input
                  type="number"
                  name="diesl"
                  value={formData.diesl}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  Steering Angle
                </label>
                <input
                  type="number"
                  name="angle_dir"
                  value={formData.angle_dir}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">Brake</label>
                <input
                  type="number"
                  name="frein"
                  value={formData.frein}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  Post Speed
                </label>
                <input
                  type="number"
                  name="post_vitesse"
                  value={formData.post_vitesse}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>
            </div>

            <button
              type="submit"
              disabled={isLoading}
              className="w-full py-3 px-4 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {isLoading ? (
                <span className="inline-flex items-center">
                  <Loader2 className="animate-spin mr-2 h-4 w-4" />
                  Processing...
                </span>
              ) : (
                "Get Prediction"
              )}
            </button>
          </form>
        </div>
      </div>
    </div>
  );
};

export default VehiclePrediction;
