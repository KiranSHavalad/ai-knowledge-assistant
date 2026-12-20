import { useEffect, useState } from "react";
import { getHealth } from "../services/api.js";

export default function useBackendStatus() {
  const [status, setStatus] = useState({ state: "checking", health: null });

  useEffect(() => {
    let active = true;
    const check = async () => {
      try {
        const health = await getHealth();
        if (active) setStatus({ state: "connected", health });
      } catch {
        if (active) setStatus({ state: "disconnected", health: null });
      }
    };

    check();
    const intervalId = window.setInterval(check, 30000);
    return () => {
      active = false;
      window.clearInterval(intervalId);
    };
  }, []);

  return status;
}
