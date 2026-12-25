import { Toaster, toast } from 'sonner';

export default function App() {

  return (
    <>
      <section>
        <h1 className="text-3xl font-bold underline">
          Welcome to the TOC System Application!
        </h1>

        <Toaster />
      <button onClick={() => toast('My first toast')}>Give me a toast</button>
      </section>
    </>
  )
}
