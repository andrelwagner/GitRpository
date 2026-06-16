import { Composition } from "remotion";
import { LogoComp } from "./LogoComp";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="LogoComp"
        component={LogoComp}
        durationInFrames={150}
        fps={30}
        width={1920}
        height={614}
        defaultProps={{}}
      />
    </>
  );
};
