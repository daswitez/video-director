/**
 * Product turn: a phone comes down, turns to camera and lands, then a line of text appears.
 * Shows: three-point light, one camera move, a contact shadow, everything driven by the frame.
 * Tested with Remotion 4.0.553 and React 19. Register it at 1280x720, 30 fps, 120 frames.
 * Needs: remotion, @remotion/three, three, @react-three/fiber
 */
import { ThreeCanvas } from "@remotion/three";
import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import * as THREE from "three";

// Placeholder look. Replace with values from the brand folder.
const look = { background: "#e9e9ec", body: "#26262b", screen: "#6b7cff", text: "#1b1b1f", font: "sans-serif" };

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const settle = Easing.bezier(0.16, 1, 0.3, 1);

const roundedRect = (w: number, h: number, r: number) => {
  const s = new THREE.Shape();
  const x = -w / 2;
  const y = -h / 2;
  s.moveTo(x + r, y);
  s.lineTo(x + w - r, y).absarc(x + w - r, y + r, r, -Math.PI / 2, 0, false);
  s.lineTo(x + w, y + h - r).absarc(x + w - r, y + h - r, r, 0, Math.PI / 2, false);
  s.lineTo(x + r, y + h).absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI, false);
  s.lineTo(x, y + r).absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5, false);
  return s;
};

const Phone: React.FC = () => {
  const body = React.useMemo(
    () => new THREE.ExtrudeGeometry(roundedRect(1.5, 3, 0.24), { depth: 0.1, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 6, curveSegments: 24 }),
    [],
  );
  const screen = React.useMemo(() => new THREE.ShapeGeometry(roundedRect(1.38, 2.88, 0.19), 24), []);
  return (
    <group>
      <mesh geometry={body} castShadow>
        <meshStandardMaterial color={look.body} metalness={0.6} roughness={0.35} />
      </mesh>
      {/* toneMapped={false} keeps screen colors true. Use a texture here for a real app screen. */}
      <mesh geometry={screen} position={[0, 0, 0.135]}>
        <meshBasicMaterial color={look.screen} toneMapped={false} />
      </mesh>
    </group>
  );
};

export const ProductTurn: React.FC = () => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();

  const enter = interpolate(frame, [0, 45], [0, 1], { ...clamp, easing: settle });
  const drift = interpolate(frame, [45, 120], [0, 0.12]); // never fully still, never distracting
  const text = interpolate(frame, [48, 66], [0, 1], { ...clamp, easing: settle });

  return (
    <AbsoluteFill style={{ backgroundColor: look.background }}>
      <ThreeCanvas width={width} height={height} shadows camera={{ position: [0, 0.5, 7], fov: 32 }}>
        <ambientLight intensity={0.7} />
        {/* Key, large and to one side */}
        <directionalLight position={[4, 6, 5]} intensity={2.4} castShadow shadow-mapSize={[2048, 2048]} shadow-radius={8} />
        {/* Fill, weaker, from the other side */}
        <directionalLight position={[-5, 2, 4]} intensity={0.7} />
        {/* Rim, from behind, separates the object from the background */}
        <directionalLight position={[-3, 4, -5]} intensity={2} />
        <group position={[1.35, (1 - enter) * 0.8, 0]} rotation={[0, (1 - enter) * -2.2 - 0.38 + drift, 0]}>
          <Phone />
        </group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -1.62, 0]} receiveShadow>
          <planeGeometry args={[40, 40]} />
          <shadowMaterial opacity={0.22} />
        </mesh>
      </ThreeCanvas>
      <div style={{ position: "absolute", left: "9%", top: "40%", fontFamily: look.font, fontWeight: 600, fontSize: height * 0.1, lineHeight: 1, letterSpacing: "-0.04em", color: look.text, opacity: text, transform: `translateY(${(1 - text) * 24}px)` }}>
        One idea.
        <br />
        One object.
      </div>
    </AbsoluteFill>
  );
};
