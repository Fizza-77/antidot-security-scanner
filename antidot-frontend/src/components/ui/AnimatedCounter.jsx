import { useEffect, useState } from "react";

export default function AnimatedCounter({ value, duration = 800 }) {
  const [display, setDisplay] = useState(0);

  useEffect(() => {
    const target = Math.max(0, Math.round(Number(value) || 0));
    if (target === 0) {
      setDisplay(0);
      return;
    }

    let start = 0;
    const step = Math.max(1, Math.ceil(target / (duration / 16)));
    const timer = setInterval(() => {
      start += step;
      if (start >= target) {
        setDisplay(target);
        clearInterval(timer);
      } else {
        setDisplay(start);
      }
    }, 16);

    return () => clearInterval(timer);
  }, [value, duration]);

  return <span className="animate-count-up">{display}</span>;
}
