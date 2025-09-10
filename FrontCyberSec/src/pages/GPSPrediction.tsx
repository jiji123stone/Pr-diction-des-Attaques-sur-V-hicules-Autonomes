import { useState } from "react";
import { useToast } from "@/components/ui/use-toast";
import { Loader2 } from "lucide-react";
import { ENDPOINTS } from "@/config/api";

interface GPSFormData {
  yaw: string;
  velocity: string;
  distance_to_home: string;  // Changed from distanceToHome
  heading: string;
  gps_latitude: string;     // Changed from latitude
  gps_longitude: string;    // Changed from longitude
  xtrack_error: string;     // Changed from xTrackError
}

const GPSPrediction = () => {
  const { toast } = useToast();
  const [isLoading, setIsLoading] = useState(false);
  const [formData, setFormData] = useState<GPSFormData>({
    yaw: "",
    velocity: "",
    distance_to_home: "",
    heading: "",
    gps_latitude: "",
    gps_longitude: "",
    xtrack_error: "",
  });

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
      const formDataForFlask = new FormData();
      Object.entries(formData).forEach(([key, value]) => {
        formDataForFlask.append(key, value);
      });

      const response = await fetch(ENDPOINTS.GPS_PREDICT, {
        method: "POST",
        body: formDataForFlask,
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      toast({
        title: "Prediction Complete",
        description: `GPS Spoofing Detection Result: ${data.predictionGps === 1 ? "Spoofing Detected" : "No Spoofing Detected"}`,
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
            GPS Spoofing Detection
          </h1>
          <p className="text-gray-600 mb-8">
            Enter the GPS data points below to detect potential spoofing attempts.
          </p>

          <form onSubmit={handleSubmit} className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  Yaw (deg)
                </label>
                <input
                  type="number"
                  name="yaw"
                  value={formData.yaw}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  Velocity (m/s)
                </label>
                <input
                  type="number"
                  name="velocity"
                  value={formData.velocity}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  Distance to Home (m)
                </label>
                <input
                  type="number"
                  name="distance_to_home"
                  value={formData.distance_to_home}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  Heading (deg)
                </label>
                <input
                  type="number"
                  name="heading"
                  value={formData.heading}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  GPS Latitude
                </label>
                <input
                  type="number"
                  name="gps_latitude"
                  value={formData.gps_latitude}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  GPS Longitude
                </label>
                <input
                  type="number"
                  name="gps_longitude"
                  value={formData.gps_longitude}
                  onChange={handleInputChange}
                  className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-primary/20 focus:border-primary transition-colors"
                  required
                />
              </div>

              <div className="space-y-2 md:col-span-2">
                <label className="text-sm font-medium text-gray-700">
                  X-Track Error (m)
                </label>
                <input
                  type="number"
                  name="xtrack_error"
                  value={formData.xtrack_error}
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

export default GPSPrediction;