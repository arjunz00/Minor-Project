function VideoDemo() {
  return (
    <video controls width="100%">
      <source src="/demo.mp4" type="video/mp4" />
      Your browser does not support video.
    </video>
  );
}

export default VideoDemo;
